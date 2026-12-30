"""Read a sealed 45D integer-ray bundle. Requires Python 3.11+ and NumPy.
The optional all-pairs paths also require the bundled CUDA kernels.
All indices are zero-based. A partial run can only reject a candidate.
"""
from pathlib import Path
import argparse,hashlib,json,sys
from math import isqrt
import numpy as np

HERE=Path(__file__).resolve().parent

def check():
    if not __debug__:raise RuntimeError('Assertions must be enabled')
    if any((p/'STOP').exists() for p in [HERE,*HERE.parents]):raise SystemExit('STOP')

def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def data():
    check()
    info=json.loads((HERE/'rays.json').read_bytes())
    def read(name,shape,dtype):
        assert Path(name).name==name
        path=HERE/name
        assert digest(path)==info['hashes'][name]
        a=np.load(path,mmap_mode='r',allow_pickle=False)
        assert a.shape==shape and a.dtype==np.dtype(dtype)
        return a
    G=read('gram.npy',(45,45),'<i8')
    assert np.array_equal(G,G.T)
    # Fraction-free symmetric elimination. Positive successive pivots
    # prove positive definiteness over the rationals.
    mat=G.astype(object);last=1
    for _ in range(45):
        pivot=int(mat[0,0]);assert pivot>0
        mat=pivot*mat[1:,1:]-np.outer(mat[1:,0],mat[0,1:])
        assert not (mat%last).any()
        mat//=last;last=pivot
    q=read('moving.npy',(969006,45),'<i8')
    assert int(q.min())>-(1<<63)
    assert int(abs(q).max())*max(sum(abs(int(s)) for s in v) for v in G)<2**63
    for k in range(0,len(q),8192):
        check();assert np.any(q[k:k+8192],axis=1).all()
    assert 45**2*32768**2*int(abs(G).max())<2**63
    fixed=[];cursor=len(q)
    for name,start,n in info['fixed']:
        assert start==cursor and n>0
        x=read(name,(n,45),'<i2')
        norm=None
        for k in range(0,n,16384):
            check();a=x[k:k+16384]
            val=((a@G)*a).sum(1)
            if norm is None:norm=int(val[0])
            assert norm>0 and (val==norm).all()
        fixed.append((cursor,x,norm));cursor+=n
    assert cursor==info['count']==7672849
    return G,q,fixed

def row(q,fixed,i):
    assert 0<=i<7672849
    if i<len(q):return q[i]
    return next(x[i-base] for base,x,n in fixed if base<=i<base+len(x))

def compare(G,x,y):
    # Python integers throughout, independent of the accelerator.
    a=x.astype(object);b=y.astype(object)
    f=a@G
    A=int(f@a);B=int(b@G@b);s=int(f@b)
    assert A>0 and B>0
    return A,B,s,s<=0 or 4*s*s<=A*B

def cpu(geom,pairs):
    G,q,bank=geom
    least=None
    for k,(i,j) in enumerate(pairs):
        if k%500==0:check()
        i,j=int(i),int(j)
        assert i!=j
        a,b,s,valid=compare(G,row(q,bank,i),row(q,bank,j))
        if not valid:raise ValueError(('violating pair',i,j,a,b,s))
        if s>0 and (least is None or s*s*least[1]>least[0]*a*b):
            least=(s*s,a*b,i,j)
    print('CPU subset only, tested',len(pairs),'largest positive squared cosine',least,flush=True)

def fixed_blocks(G,bank):
    for start,x,norm in bank:
        # The offset can be any representative of this residue class.
        c=(x[0].astype('i8')+162)%324-162
        for k in range(0,len(x),16384):
            check()
            a=x[k:k+16384].astype('i8');f=a@G
            assert not (f%324).any() and not ((a-c)%324).any()
            u=f//324;v=(a-c)//324
            assert max(abs(u).max(),abs(v).max())<=127
            def pad(y):return np.pad(y.astype('i1'),((0,0),(0,3)))
            yield start+k,pad(u),pad(v),c,norm

def scan(geom,kind,limit):
    import kernels as gpu
    G,q,bank=geom
    cls={'moving':gpu.Direct,'cross':gpu.Cross,'fixed':gpu.Exact}[kind]
    def pairs(n):return n*(n-1)//2
    m=len(q);frozen=7672849-m
    required=dict(moving=pairs(m),cross=m*frozen,fixed=pairs(frozen))[kind]
    engine=cls();seen=tiles=0
    try:
        engine.test()
        blocks=list(fixed_blocks(G,bank)) if kind!='moving' else []
        if kind=='fixed':
            for r,(i,a,_,_,A) in enumerate(blocks):
                for j,_,b,c,B in blocks[r:]:
                    check()
                    if limit and tiles>=limit:return seen,required
                    bound=(isqrt(A*B)//2-324*(a[:,:45]@c))//324**2
                    hit=engine.scan(a,b,bound,i==j)
                    if hit is not None:raise ValueError(('fixed',i+hit[0],j+hit[1]))
                    seen+=pairs(len(a)) if i==j else len(a)*len(b);tiles+=1
        elif kind=='cross':
            for i in range(0,m,8192):
                x=q[i:i+8192]
                length=((x@G).astype(object)*x).sum(1)
                engine.query(gpu.pack(x));bounds={}
                for j,b,_,_,B in blocks:
                    check()
                    if limit and tiles>=limit:return seen,required
                    if B not in bounds:
                        bounds[B]=np.array([isqrt(int(v)*B)//648 for v in length],'i8')
                    hit=engine.scan(b.view('<i4').T,bounds[B])
                    if hit is not None:raise ValueError(('cross',i+hit[0],j+hit[1]))
                    seen+=len(x)*len(b);tiles+=1
        else:
            forms=q@G;norms=np.empty(m,dtype=object)
            for k in range(0,m,4096):
                check();s=slice(k,k+4096)
                norms[s]=(forms[s].astype(object)*q[s]).sum(1)
            assert min(norms)>0
            lo=[int(min(norms[k:k+4096])) for k in range(0,m,4096)]
            for i in range(0,m,4096):
                a=forms[i:i+4096]
                for j in range(i,m,4096):
                    check()
                    if limit and tiles>=limit:return seen,required
                    b=q[j:j+4096]
                    cut=isqrt(lo[i//4096]*lo[j//4096])//2
                    u,v=engine.scan(a,b,cut,int(i==j))
                    for r,s in zip(u,v):
                        if not compare(G,q[i+r],q[j+s])[3]:
                            raise ValueError(('moving',i+r,j+s))
                    seen+=pairs(len(a)) if i==j else len(a)*len(b);tiles+=1
    finally:engine.close()
    assert seen==required
    return seen,required

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pair',type=int,nargs=2,action='append')
    parser.add_argument('--pairs',type=Path,help='integer pair array in NumPy .npy format')
    parser.add_argument('--scan',choices=['moving','fixed','cross','all'])
    parser.add_argument('--limit',type=int,default=0,help='maximum tiles per partition, zero means all')
    args=parser.parse_args();check();assert args.limit>=0
    geom=data()
    print('Validated positive metric, data hashes and 7,672,849 nonzero rows. Pair tests separate.',flush=True)
    if args.pair:cpu(geom,args.pair)
    if args.pairs:
        p=np.load(args.pairs,allow_pickle=False)
        assert p.ndim==2 and p.shape[1]==2 and p.dtype.kind in 'iu'
        cpu(geom,p)
    if args.scan:
        total=0
        for k in (['moving','fixed','cross'] if args.scan=='all' else [args.scan]):
            n,goal=scan(geom,k,args.limit);total+=n
            print(k,n,'of',goal,flush=True)
        if total==29436302051976:print('All unordered pairs passed.')
        else:print('Partial check only.')
