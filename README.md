<h2 align="center"><img src="assets/loopopt.png" width="36" height="36" align="absmiddle" alt=""> LoopOPT: Iterative Optimization with Verifiable Feedback</h2>

<p align="center">
  <strong>Author</strong> &nbsp;Yingying Yu &nbsp;&middot;&nbsp; <strong>Contact</strong> &nbsp;<a href="mailto:yingyinyu3-c@my.cityu.edu.hk">yingyinyu3-c@my.cityu.edu.hk</a>
</p>

## News

**December 30, 2026** — LoopOPT constructed **7,672,849 points in 45D**, three more than the 7,672,846 listed in [Henry Cohn’s table](https://cohn.mit.edu/kissing-numbers/) when we checked on December 30. An independent integer verifier checked all **29,436,302,051,976** unordered pairs with zero violations. [Download the coordinates and verifier](https://github.com/YUYING07/LoopOPT/releases/download/kissing-45d-7672849/LoopOPT-45D-7672849.zip) · [Verification details](assets/kissing-numbers/45D/README.md)

**December 29, 2026** — [Henry Cohn’s table](https://cohn.mit.edu/kissing-numbers/#20) now credits LoopOPT for the lower bounds in **31–35 dimensions**. A further search improved the listed counts in [33D, 34D and 35D](#kissing-numbers).

## Method

<a name="unified-search-across-both-objectives"></a>

**Kissing numbers.** LoopOPT adopts the Gram matrix formulation used by [Chengdong Ma et al. in PackingStar](https://arxiv.org/html/2511.13391v5) and applies its own iterative search. For $N$ unit vectors, $G_{ij}=\langle u_i,u_j\rangle$ is the cosine of the angle between two directions. The off-diagonal bound enforces a minimum angle of $60^\circ$.

```math
\max N \qquad \text{subject to}\quad G\succeq 0,\quad \mathrm{rank}(G)\le d,\quad G_{ii}=1,\quad G_{ij}\le\frac{1}{2}\quad(i\ne j).
```

**Sphere packing.** For $M$ centers $x_i$ in a periodic cell with basis $B$, maximize squared center density $q$. For spheres of radius $r$, centers must be at least $2r$ apart.

```math
\max q,\qquad q=\left(\frac{M r^d}{|\det B|}\right)^2,\qquad \lVert x_i-x_j+Bz\rVert_2\ge 2r.
```

The constraint covers all periodic images $z\in\mathbb{Z}^d$ except self-pairs with $i=j$ and $z=0$.

### LoopOPT pseudocode

The [LoopOPT experiment](assets/kissing-numbers/earlier-runs.md) used this loop for each dimension $d=2,\ldots,35$ and objective ($F=N$ or $F=q$). Each group proposes compatible blocks $P$ for a selection $S$ in family $f$. The conflict graph $H_f$ identifies displaced blocks $D$. The search records their count in $C$ to guide later proposals. Following Lyceum, the four groups exchange blocks every fourth round. LoopOPT tracks local winners $L_{g,f}$ and verifies the overall winner $S^\star$ using exact arithmetic.

```math
\begin{array}{rl}
1 & \mathbf{input}\quad d,\ F,\ \text{block families and conflict graphs }H_f
\\ 2 & L\gets\mathrm{InitGroups}(4),\quad C\gets 0,\quad S^\star\gets\emptyset
\\ 3 & \mathbf{for}\ t=1,\ldots,64\ \mathbf{do}
\\ 4 & \quad\mathbf{for}\ k=1,\ldots,128\ \mathbf{do}
\\ 5 & \qquad g\gets 1+((k-1)\bmod 4)
\\ 6 & \qquad (f,S,P)\gets\mathrm{Propose}(g,L,C)
\\ 7 & \qquad D\gets S\cap\bigcup_{b\in P}\mathcal{N}_{H_f}(b)
\\ 8 & \qquad S'\gets\mathrm{Refill}_{H_f}\big((S\setminus D)\cup P\big)
\\ 9 & \qquad C\gets\mathrm{RecordConflicts}(C,g,f,P,|D|)
\\ 10 & \qquad L_{g,f}\gets\mathrm{Better}_F(L_{g,f},S'),\quad S^\star\gets\mathrm{Better}_F(S^\star,S')
\\ 11 & \quad\mathbf{if}\ t\bmod 4=0\ \mathbf{then}\quad\mathrm{ShareBlocks}(L),\quad C\gets C/2
\\ 12 & \mathbf{return}\ S^\star\ \mathbf{if}\ \mathrm{VerifyExact}(S^\star)\ \mathbf{else}\ \text{no result}
\end{array}
```

## Kissing numbers

<a name="verified-kissing-configurations"></a>

LoopOPT improved the reference lower bounds in four dimensions, with **442,530 points in 33D** (+144), **456,534 in 34D** (+64), **482,204 in 35D** (+176) and **7,672,849 in 45D** (+3). Independent integer checks verified every pair in all four configurations.

![Kissing number lower bounds in dimensions 11–48. LoopOPT exceeds the reference in 33D–35D and 45D and matches it in the other 34 dimensions shown.](assets/kissing-numbers/kissing-11-48-verified.png)

<a name="before-the-december-29-update"></a>

[45D verification package](https://github.com/YUYING07/LoopOPT/releases/download/kissing-45d-7672849/LoopOPT-45D-7672849.zip) · [Figure (PDF)](assets/kissing-numbers/kissing-11-48-verified.pdf) · [Full comparison and sources](assets/kissing-numbers/comparison.md) · [Before the Dec 29, 2026 update](assets/kissing-numbers/kissing-before-cohn-update-2026-12-29.png)

*Known Best uses the higher of [Henry Cohn’s December 29, 2026 lower bounds](https://cohn.mit.edu/kissing-numbers/) and [Alexey Kravatskiy’s 31D–35D results](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim31-35-e8-exchanges) where both are available.*

The 25D–31D counts exceed PackingStar (PS). The archive uses public starting configurations in 31D and 36D–48D, including [Kravatskiy’s 7,672,846-point construction](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim45-nine-movable-groups).

## Sphere packing density maximization · 2D–35D

LoopOPT matched the [best known density](https://cohn.mit.edu/sphere-packing/) in **33 of 34 dimensions**. The only gap was **0.195631% in 26D**. No result exceeded the reference.

![Sphere packing density in 2D–35D. LoopOPT matches the best known density in 33 dimensions. The gap in 26D is 0.195631%.](assets/loopopt-density-max.png)

[Full comparison and sources](assets/sphere-packing/README.md)

## Citation

```bibtex
@misc{yu2026loopopt,
  author       = {Yingying Yu},
  title        = {{LoopOPT}: Iterative Optimization with Verifiable Feedback},
  year         = {2026},
  howpublished = {GitHub repository},
  url          = {https://github.com/YUYING07/LoopOPT}
}
```

## References

1. Henry Cohn. [Table of kissing number bounds](https://dspace.mit.edu/handle/1721.1/153312). DSpace@MIT, 2024. [Online table](https://cohn.mit.edu/kissing-numbers/), December 29, 2026 snapshot.
2. Chengdong Ma et al. [Finding Kissing Numbers with Game-theoretic Reinforcement Learning](https://arxiv.org/abs/2511.13391v5). arXiv:2511.13391, 2025. Version 5, September 2026.
