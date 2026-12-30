"""Verification kernels copied from the local, hash-bound scan sources."""
import os,sys,ctypes as c
from pathlib import Path
import numpy as np
P=c.c_void_p
def check():
    if not __debug__:raise RuntimeError('Assertions must be enabled')
    root=Path(__file__).resolve().parent
    if any((p/'STOP').exists() for p in [root,*root.parents]):raise SystemExit('STOP')


# mask45.py SHA256 dfed29ef954b49a588011319f3a583a8995bd78e0967280daa180ab769992b77

def ok(code):
    if code:
        raise RuntimeError(f'CUDA error {code}')

class Mask:

    def setup(self, source, entry, sizes):
        root = Path(sys.prefix) / 'Lib/site-packages/torch/lib'
        self.folder = os.add_dll_directory(str(root))
        self.rt = c.WinDLL(str(root / 'cudart64_12.dll'))
        self.drv = c.WinDLL('nvcuda.dll')
        ok(self.rt.cudaFree(None))
        free, total = (c.c_size_t(), c.c_size_t())
        ok(self.rt.cudaMemGetInfo(c.byref(free), c.byref(total)))
        if free.value < 512 * 1024 ** 2:
            raise RuntimeError('GPU busy')
        self.builtin = c.WinDLL(str(root / 'nvrtc-builtins64_124.dll'))
        nv = c.WinDLL(str(root / 'nvrtc64_120_0.dll'))
        prog = P()
        ok(nv.nvrtcCreateProgram(c.byref(prog), source, b'mask.cu', 0, None, None))
        try:
            opts = (c.c_char_p * 1)(b'--gpu-architecture=compute_80')
            if nv.nvrtcCompileProgram(prog, 1, opts):
                n = c.c_size_t()
                ok(nv.nvrtcGetProgramLogSize(prog, c.byref(n)))
                message = c.create_string_buffer(n.value)
                ok(nv.nvrtcGetProgramLog(prog, message))
                raise RuntimeError(message.value)
            size = c.c_size_t()
            ok(nv.nvrtcGetPTXSize(prog, c.byref(size)))
            ptx = c.create_string_buffer(size.value)
            ok(nv.nvrtcGetPTX(prog, ptx))
        finally:
            ok(nv.nvrtcDestroyProgram(c.byref(prog)))
        self.module = P()
        self.fn = P()
        ok(self.drv.cuModuleLoadData(c.byref(self.module), ptx))
        ok(self.drv.cuModuleGetFunction(c.byref(self.fn), self.module, entry))
        self.ptrs = []
        for size in sizes:
            p = P()
            ok(self.rt.cudaMalloc(c.byref(p), c.c_size_t(size)))
            self.ptrs.append(p)

    def send(self, key, x):
        a = np.ascontiguousarray(x)
        ok(self.rt.cudaMemcpy(self.ptrs[key], P(a.ctypes.data), c.c_size_t(a.nbytes), 1))

    def close(self):
        for p in self.ptrs:
            ok(self.rt.cudaFree(p))
        ok(self.drv.cuModuleUnload(self.module))
        self.folder.close()

# direct_moving45.py SHA256 7b362509d983f96d82ff9a18401d2cf73fe48d4496fe3d67b38a8a4017a26171

direct_moving45_K = 4096

direct_moving45_CAP = 262144

direct_moving45_SRC = b'\ntypedef unsigned long long U;\ntypedef long long S;\nextern "C" __global__ void direct(const S *left,const S *right,\n    int *hits,int m,int n,int diagonal,U H,U L) {\n    int j=blockIdx.x*32+threadIdx.x,i=blockIdx.y*8+threadIdx.y;\n    if(i>=m || j>=n || (diagonal && j<=i))return;\n    U hi=0,lo=0;\n    #pragma unroll 5\n    for(int k=0;k<45;k++){\n        S a=left[k*m+i],b=right[k*n+j];\n        U v=(U)a*(U)b;\n        U t=lo+v;\n        hi+=(U)__mul64hi(a,b)+(t<lo);\n        lo=t;\n    }\n    const U sign=1ull<<63;\n    if((hi^sign)>(H^sign) || (hi==H && lo>L)){\n        int p=atomicAdd(hits,1);\n        if(p<262144) hits[1+p]=i*n+j;\n    }\n}\n'

class Direct(Mask):

    def __init__(self):
        self.setup(direct_moving45_SRC, b'direct', [direct_moving45_K * 45 * 8, direct_moving45_K * 45 * 8, (direct_moving45_CAP + 1) * 4])

    def scan(self, a, b, cut, diagonal):
        check()
        m, n = (len(a), len(b))
        assert a.dtype == b.dtype == np.int64 and 0 < m <= direct_moving45_K and (0 < n <= direct_moving45_K)
        assert a.shape == (m, 45) and b.shape == (n, 45) and (not diagonal or m == n)
        assert min(a.min(), b.min()) > -(1 << 63)
        assert 45 * int(abs(a).max()) * int(abs(b).max()) < 1 << 127
        assert type(cut) is int and -(1 << 127) <= cut < 1 << 127
        self.send(0, a.T)
        self.send(1, b.T)
        count = np.zeros(1, 'i4')
        self.send(2, count)
        mask = (1 << 64) - 1
        args = self.ptrs + [c.c_int(m), c.c_int(n), c.c_int(diagonal), c.c_ulonglong(cut >> 64 & mask), c.c_ulonglong(cut & mask)]
        params = (P * len(args))(*(c.addressof(x) for x in args))
        ok(self.drv.cuLaunchKernel(self.fn, (n + 31) // 32, (m + 7) // 8, 1, 32, 8, 1, 0, None, params, None))
        ok(self.rt.cudaMemcpy(P(count.ctypes.data), self.ptrs[2], c.c_size_t(4), 2))
        assert 0 <= count[0] <= direct_moving45_CAP
        idx = np.empty(int(count[0]), 'i4')
        if len(idx):
            ok(self.rt.cudaMemcpy(P(idx.ctypes.data), P(self.ptrs[2].value + 4), c.c_size_t(idx.nbytes), 2))
            idx.sort()
            assert idx[0] >= 0 and idx[-1] < m * n and np.all(np.diff(idx) > 0)
        i, j = (idx // n, idx % n)
        if diagonal:
            assert np.all(i < j)
        return (i, j)

    def test(self):
        gen = np.random.default_rng(450124)
        for m, n in ((1, 1), (8, 32), (33, 33), (57, 131), (128, 128), (direct_moving45_K, 3), (3, direct_moving45_K)):
            check()
            a = gen.integers(-2 ** 53, 2 ** 53, (m, 45), dtype='i8')
            b = gen.integers(-2 ** 41, 2 ** 41, (n, 45), dtype='i8')
            a[0] = 0
            a[0, 0:3] = [2 ** 47, -2 ** 47, 1]
            for k in range(min(n, 3)):
                b[k, :3] = [2 ** 40 + 2 ** 17, 2 ** 40, k - 1]
            raw = a.astype(object) @ b.T
            for diag in [0, 1] if m == n else [0]:
                for cut in (-1, 0, 2 ** 64 - 1, 2 ** 64, int(raw[-1, -1]), int(raw.max()) - 1):
                    expected = raw > cut
                    if diag:
                        expected = np.triu(expected, 1)
                    i, j = self.scan(a, b, cut, diag)
                    assert np.array_equal(i * n + j, np.flatnonzero(expected))
        print('signed two-word dot product controls passed', flush=True)

# fixed45.py SHA256 bda7f86b2716486f07e13820b1705fb97d0b840bebc43a3294aa0303804d09ef

fixed45_K = 16384

fixed45_SRC = b'\nextern "C" __global__ void fixed(const int *a,const int *b,const int *cut,\n                                int *fail,int m,int n,int diagonal) {\n    int x=threadIdx.x,y=threadIdx.y;\n    int i=blockIdx.y*64+y,j=blockIdx.x*64+x;\n    if(diagonal && blockIdx.x<blockIdx.y)return;\n    int z[4][4]={0};\n    #pragma unroll\n    for(int k=0;k<12;++k) {\n        int u[4],v[4];\n        #pragma unroll\n        for(int t=0;t<4;t++){\n            u[t]=i+16*t<m ? a[k*m+i+16*t]:0;\n            v[t]=j+16*t<n ? b[k*n+j+16*t]:0;\n        }\n        #pragma unroll\n        for(int r=0;r<4;r++){\n            #pragma unroll\n            for(int s=0;s<4;s++)z[r][s]=__dp4a(u[r],v[s],z[r][s]);\n        }\n    }\n    int first=2147483647;\n    #pragma unroll\n    for(int r=0;r<4;r++){\n        int p=i+16*r;\n        if(p>=m)continue;\n        #pragma unroll\n        for(int s=0;s<4;s++){\n            int q=j+16*s;\n            if(q<n && (!diagonal || q>p) && z[r][s]>cut[p])\n                first=min(first,p*n+q);\n        }\n    }\n    if(first!=2147483647)atomicMin(fail,first);\n}\n'

class Exact(Mask):

    def __init__(self):
        self.setup(fixed45_SRC, b'fixed', [48 * fixed45_K, 48 * fixed45_K, 4 * fixed45_K, 4])

    def scan(self, a, b, cut, diag=False):
        check()
        m, n = (len(a), len(b))
        assert 0 < m <= fixed45_K and 0 < n <= fixed45_K and (not diag or m == n)
        assert a.shape == (m, 48) and b.shape == (n, 48) and (a.dtype == b.dtype == np.int8)
        assert cut.shape == (m,) and abs(cut).max() < 2 ** 30
        self.send(0, a.view('<i4').T)
        self.send(1, b.view('<i4').T)
        self.send(2, cut.astype('i4'))
        result = np.array([2147483647], dtype='i4')
        self.send(3, result)
        params = self.ptrs + [c.c_int(m), c.c_int(n), c.c_int(int(diag))]
        args = (P * len(params))(*(c.addressof(v) for v in params))
        ok(self.drv.cuLaunchKernel(self.fn, (n + 63) // 64, (m + 63) // 64, 1, 16, 16, 1, 0, None, args, None))
        ok(self.rt.cudaMemcpy(P(result.ctypes.data), self.ptrs[3], c.c_size_t(4), 2))
        return None if result[0] == 2147483647 else divmod(int(result[0]), n)

    def test(self):
        rng = np.random.default_rng(450080)
        for m, n in [(1, 1), (31, 32), (63, 63), (64, 64), (243, 399), (515, 515)]:
            a = rng.integers(-128, 128, (m, 48), dtype='i1')
            b = rng.integers(-128, 128, (n, 48), dtype='i1')
            prod = a.astype('i8') @ b.T
            for diag in [False, True] if m == n else [False]:
                val = np.where(np.triu(np.ones((m, n), bool), 1), prod, -10 ** 8) if diag else prod
                cut = val.max(1)
                assert self.scan(a, b, cut, diag) is None
                for i in sorted({0, m // 2, m - 1}):
                    h = cut.copy()
                    h[i] -= 1
                    expected = None if cut[i] == -10 ** 8 else (i, int(val[i].argmax()))
                    assert self.scan(a, b, h, diag) == expected
        print('signed products and strict threshold controls passed', flush=True)

# direct_cross45.py SHA256 45695ed913ec75282d93ae6b1384557f55c25b53016497808c2877f65058d685

direct_cross45_M = 8192

direct_cross45_W = 16384

direct_cross45_SRC = b'\nextern "C" __global__ void allcross(const int *query,const int *anchor,\n                       const long long *bound,int *first,int m,int n) {\n    int row=blockIdx.y*32+threadIdx.y,col=blockIdx.x*32+threadIdx.x;\n    long long prod[2][2]={0};\n    #pragma unroll 1\n    for(int h=5;h>=0;--h){\n        int z[2][2]={0};\n        #pragma unroll\n        for(int k=0;k<12;k++){\n            int a[2],b[2];\n            #pragma unroll\n            for(int l=0;l<2;l++){\n                int i=row+16*l,j=col+16*l;\n                a[l]=i<m?query[(h*12+k)*m+i]:0;\n                b[l]=j<n?anchor[k*n+j]:0;\n            }\n            #pragma unroll\n            for(int r=0;r<2;r++){\n                #pragma unroll\n                for(int s=0;s<2;s++)z[r][s]=__dp4a(a[r],b[s],z[r][s]);\n            }\n        }\n        #pragma unroll\n        for(int r=0;r<2;r++){\n            #pragma unroll\n            for(int s=0;s<2;s++)prod[r][s]=256LL*prod[r][s]+z[r][s];\n        }\n    }\n    for(int r=0;r<2;r++){\n        int i=row+16*r;\n        if(i>=m)continue;\n        for(int s=0;s<2;s++){\n            int j=col+16*s;\n            if(j<n && prod[r][s]>bound[i])atomicMin(first,i*n+j);\n        }\n    }\n}\n'

def pack(q):
    assert q.dtype == np.int64 and q.shape[1] == 45 and (int(abs(q).max()) < 2 ** 46)
    assert 48 * 128 ** 2 * sum((256 ** h for h in range(6))) < 2 ** 63
    y = np.pad(q, ((0, 0), (0, 3)))
    out = []
    for _ in range(6):
        d = ((y + 128) % 256 - 128).astype('i1')
        out.append(d.view('<i4').T)
        y = (y - d) // 256
    assert not y.any()
    return np.ascontiguousarray(np.vstack(out))

class Cross(Mask):

    def __init__(self):
        self.setup(direct_cross45_SRC, b'allcross', [direct_cross45_M * 288, direct_cross45_W * 48, direct_cross45_M * 8, 4])

    def query(self, q):
        self.m = q.shape[1]
        assert q.shape == (72, self.m) and q.dtype == np.int32 and (0 < self.m <= direct_cross45_M)
        self.send(0, q)

    def scan(self, b, bound):
        check()
        m = self.m
        n = b.shape[1]
        assert 0 < n <= direct_cross45_W and b.shape == (12, n) and (b.dtype == np.int32) and (n * m < 2 ** 31)
        assert bound.dtype == np.int64 and bound.shape == (m,)
        first = np.array([2147483647], dtype='i4')
        self.send(1, b)
        self.send(2, bound)
        self.send(3, first)
        args = self.ptrs + [c.c_int(m), c.c_int(n)]
        params = (P * len(args))(*(c.addressof(x) for x in args))
        ok(self.drv.cuLaunchKernel(self.fn, (n + 31) // 32, (m + 31) // 32, 1, 16, 16, 1, 0, None, params, None))
        ok(self.rt.cudaMemcpy(P(first.ctypes.data), self.ptrs[3], c.c_size_t(4), 2))
        return None if first[0] == 2147483647 else divmod(int(first[0]), n)

    def test(self):
        rng = np.random.default_rng(450126)
        for m, n in ((1, 1), (31, 33), (32, 32), (65, 63), (257, 311), (direct_cross45_M, 5), (7, direct_cross45_W)):
            a = rng.integers(-2 ** 45, 2 ** 45, (m, 45), dtype='i8')
            y = rng.integers(-128, 128, (n, 45), dtype='i1')
            y[0, :4] = [-128, -1, 0, 127]
            a[0, :4] = [2 ** 45 - 1, -2 ** 45, 128, -129]
            ref = a @ y.T
            self.query(pack(a))
            b = np.pad(y, ((0, 0), (0, 3))).view('<i4').T
            limit = ref.max(1)
            assert self.scan(b, limit) is None
            for i in {0, m // 2, m - 1}:
                test = limit.copy()
                test[i] -= 1
                assert self.scan(b, test) == (i, int(ref[i].argmax()))
        print('full six-digit, boundary and strict tie controls passed', flush=True)
