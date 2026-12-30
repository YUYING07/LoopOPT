# 7,672,849 kissing points in 45 dimensions

**Yingying Yu · LoopOPT · December 30, 2026**

[Verifier](verify.py) · [CUDA kernels](kernels.py) · [Data manifest](rays.json) · [SHA-256](SHA256SUMS) · [Verification summary](verification.json)

LoopOPT raised the 45D lower bound from **7,672,846** to **7,672,849**. We used [Alexey Kravatskiy’s nine-group construction](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim45-nine-movable-groups) as the starting point. [Henry Cohn’s table](https://cohn.mit.edu/kissing-numbers/) listed 7,672,846 when we checked on December 30. The exact maximum remains open.

## Construction

LoopOPT added three directions in successive searches. The last step added an equatorial direction that initially conflicted with 420 existing points. Coordinated changes to the movable directions resolved those conflicts while keeping 6,703,843 frozen rows unchanged. The final configuration has 969,006 movable rows, including the added directions.

## Exact verification

Each integer row $x$ encodes a unit direction $xL/\sqrt{xGx^T}$, where $G=LL^T$ is the supplied positive definite Gram matrix. For rows $x,y$, set $A=xGx^T$, $B=yGy^T$ and $s=xGy^T$. Two distinct rows have angular separation at least 60° exactly when $s\leq 0$ or $4s^2\leq AB$.

The independent verifier used this integer test on the final rows without relying on the search neighborhoods.

| Pair class | Unordered pairs | Violations |
| --- | ---: | ---: |
| Movable with movable | 469,485,829,515 | 0 |
| Movable with frozen | 6,496,064,090,058 | 0 |
| Frozen with frozen | 22,470,752,132,403 | 0 |
| **Total** | **29,436,302,051,976** | **0** |

## Reproduce the check

The full coordinate ZIP is pending upload. The instructions below apply to the complete package.

1. Verify the ZIP against [SHA256SUMS](SHA256SUMS) and extract it. The ZIP includes the upstream MIT license.
2. Use Python 3.11 or later with NumPy and assertions enabled. For a quick CPU check of the data, metric and two sample pairs, run `python -B verify.py --pair 0 969005 --pair 969006 7672848` in the extracted directory.
3. For the full scan, follow the included Windows CUDA instructions. The supplied kernels use the CUDA 12 runtime, NVRTC 12.4 and an NVIDIA GPU with compute capability 8.0 or higher. Run `python -B verify.py --scan all`.
4. Confirm that all three counts agree with the table and the program prints `All unordered pairs passed.` A sample or interrupted run cannot establish the result.
