# Earlier LoopOPT experiments

These results document individual runs. See the [verified configurations and current comparison](comparison.md) for the counts in the archive.

## Original two-objective run

![Original search for packing density and kissing numbers](../loopopt-comparison.png)

[Vector figure](../loopopt-comparison.pdf) · [Per-dimension scores](#per-dimension-scores) · [Search method](../../README.md#unified-search-across-both-objectives)

| Range | Packing density matches | Kissing lower-bound matches | Above the public reference |
| --- | ---: | ---: | ---: |
| 2–35 | 19 / 34 | 12 / 34 | 0 on either task |
| 10–35 | 11 / 26 | 4 / 26 | 0 on either task |

The clearest example is **31D**. The unified run produced **257,518** directions. This is 272 more than the earlier specialized construction, 19,168 above the PackingStar paper and 20,072 short of the public reference. At 35D this run reached 436,236, compared with 481,996 in the earlier study. No earlier solution was substituted into this run.

The seven counts below all exceed the [PackingStar paper, v3, Table 2](https://arxiv.org/html/2511.13391v3#Sx2.T2). Only 31D exceeds the [November 11 repository update](https://github.com/CDM1619/PackingStar/tree/48cb5216d93ba661f6dc67ca13c28917b8a8e2b5#ongoing-update) among its six reported dimensions. The public lower bounds in the last column are higher in all seven cases.

| Dimension | Prior in paper | PackingStar | November update | LoopOPT | Public lower bound |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 25 | 197,048 | 197,056 | — | 197,202 | 197,601 |
| 26 | 198,512 | 198,550 | 201,180 | 200,660 | 201,236 |
| 27 | 199,976 | 200,044 | 209,862 | 208,860 | 210,108 |
| 28 | 204,368 | 204,520 | 222,104 | 221,160 | 225,072 |
| 29 | 208,272 | 209,496 | 231,774 | 225,272 | 232,936 |
| 30 | 219,984 | 220,440 | 247,992 | 229,388 | 249,860 |
| 31 | 232,874 | 238,350 | 251,254 | 257,518 | 277,590 |

### Per-dimension scores

<details>
<summary>Expand results for the original run only (34 packing and 34 kissing results)</summary>

Both gap columns use $100(1-\mathrm{score}/\mathrm{reference})$. Density gaps use volume fractions. Zero indicates exact agreement with the reference construction. All other percentages are rounded.

| Dimension | Packing fraction (%) | Density gap (%) | Directions | Public lower bound | Kissing gap (%) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 90.689968 | 0 | 6 | 6 | 0 |
| 3 | 74.048049 | 0 | 12 | 12 | 0 |
| 4 | 61.685028 | 0 | 24 | 24 | 0 |
| 5 | 46.525761 | 0 | 40 | 40 | 0 |
| 6 | 37.294755 | 0 | 72 | 72 | 0 |
| 7 | 29.529787 | 0 | 126 | 126 | 0 |
| 8 | 25.366951 | 0 | 240 | 240 | 0 |
| 9 | 14.577488 | 0 | 306 | 306 | 0 |
| 10 | 9.2021118 | 7.6240 | 500 | 510 | 1.9608 |
| 11 | 6.0432660 | 8.9225 | 566 | 604 | 6.2914 |
| 12 | 4.9454177 | 0 | 808 | 841 | 3.9239 |
| 13 | 2.8457149 | 11.1111 | 1,002 | 1,154 | 13.1716 |
| 14 | 2.1624096 | 4.0000 | 1,422 | 1,932 | 26.3975 |
| 15 | 1.6857571 | 0 | 2,340 | 2,564 | 8.7363 |
| 16 | 1.4708164 | 0 | 4,320 | 4,320 | 0 |
| 17 | 0.88113192 | 0 | 5,346 | 5,730 | 6.7016 |
| 18 | 0.61678981 | 0 | 7,398 | 8,358 | 11.4860 |
| 19 | 0.41208063 | 0.6405 | 10,668 | 12,460 | 14.3820 |
| 20 | 0.33945814 | 15.6451 | 17,400 | 19,448 | 10.5306 |
| 21 | 0.24658847 | 15.8352 | 27,720 | 31,560 | 12.1673 |
| 22 | 0.24510340 | 0 | 49,896 | 49,896 | 0 |
| 23 | 0.19053282 | 0.0979 | 93,150 | 93,150 | 0 |
| 24 | 0.19295743 | 0 | 196,560 | 196,560 | 0 |
| 25 | 0.067721201 | 0 | 197,202 | 197,601 | 0.2019 |
| 26 | 0.026922005 | 0.1956 | 200,660 | 201,236 | 0.2862 |
| 27 | 0.015759439 | 0 | 208,860 | 210,108 | 0.5940 |
| 28 | 0.010463810 | 0 | 221,160 | 225,072 | 1.7381 |
| 29 | 0.0034144647 | 29.2893 | 225,272 | 232,936 | 3.2902 |
| 30 | 0.0021915353 | 0 | 229,388 | 249,860 | 8.1934 |
| 31 | 0.00069205530 | 50.0000 | 257,518 | 277,590 | 7.2308 |
| 32 | 0.00086061392 | 22.0511 | 429,456 | 431,824 | 0.5484 |
| 33 | 0.00026353404 | 38.7628 | 429,618 | 439,490 | 2.2462 |
| 34 | 0.00015904108 | 50.0000 | 432,646 | 455,110 | 4.9359 |
| 35 | 0.000094619042 | 38.7628 | 436,236 | 481,100 | 9.3253 |

</details>

**Protocol.** Each of the 68 searches used seed 171217 and 8,192 proposal slots. The 557,056 slots include repeats. Building the geometric families and checking the winning constructions took additional work. The engine and its update rules are shared. The available blocks depend on the task and on which structures fit the dimension. The run uses mathematical structure, including code constructions, projected lattices and [products of E8 blocks](https://github.com/alexlegeartis/KissingNumbers/tree/de3e44d961d94798916849defe1ae330709b1f6d/verifications/improved/dim32-e8-alternating-forms). It generates the blocks without loading previous winning coordinates, trained weights or target values.

**References.** We froze the comparison on 28 December 2026 using [Cohn's sphere packing table](https://cohn.mit.edu/sphere-packing/) and the larger reported lower bound in [Cohn's kissing number table](https://cohn.mit.edu/kissing-numbers/) and [Kravatskiy's snapshot](https://github.com/alexlegeartis/KissingNumbers/tree/de3e44d961d94798916849defe1ae330709b1f6d). These are achievable values. An equal score alone does not establish optimality. Comparisons with published constructions concern the results only. Their computational budgets differ.

## Earlier specialized kissing experiments

How many identical spheres can touch a central sphere of the same size without overlapping one another? A configuration with *N* neighbors in *n* dimensions proves that the kissing number in that dimension is at least *N*.

**Our earlier specialized searches exceeded the listed lower bounds in dimensions 32–35.** The largest gain was in 33 dimensions, where we found **442,370 points**, an increase of **2,880**. We use “Known Best” for the lower bounds in [Henry Cohn’s table](https://cohn.mit.edu/kissing-numbers/) on December 28, 2026. Across dimensions 2–35, our results exceeded four bounds, matched 22 and fell short of eight.

![Kissing number lower bounds in dimensions 2–35. Red stars mark the four gains over Known Best. The inset compares LoopOPT with PackingStar and Known Best separately.](kissing-02-35-known-best-en.png)

[View the full-size figure as a PDF](kissing-02-35-known-best-en.pdf)

| Dimension | Known Best | Specialized search | Gain |
| ---: | ---: | ---: | ---: |
| 32 | 431,824 | 431,840 | **+16** |
| 33 | 439,490 | 442,370 | **+2,880** |
| 34 | 455,110 | 456,454 | **+1,344** |
| 35 | 481,100 | 481,996 | **+896** |

**Construction and verification.** Building on [A. Kravatskiy’s constructions](https://github.com/alexlegeartis/KissingNumbers/tree/de3e44d961d94798916849defe1ae330709b1f6d), we searched for compatible groups of 16 points to add to a base of 423,360 points. Independent CPU and GPU checks covered all 411,422,793,986 pairs across the four configurations. Every pair of directions formed an angle of at least 60°. The checks establish that these configurations are feasible. They do not prove optimality.

**PackingStar comparison.** The specialized counts exceeded those in the [PackingStar paper](https://arxiv.org/html/2511.13391v5) in all seven dimensions from 25 to 31. Against the team’s [November 2026 update](https://github.com/CDM1619/PackingStar/tree/48cb5216d93ba661f6dc67ca13c28917b8a8e2b5#ongoing-update), our counts were higher in dimensions 27–31 and 8 points lower in dimension 26. Neither source reports counts for dimensions 32–35. In dimension 13, our 1,154 points have rational coordinates and match the best known lower bound even without the rationality requirement.

### Feedback in the earlier experiments

In the earlier study, a language model proposed construction rules based on scores and failed checks. Parallel searches tested those rules.

| Step | Action | What we record |
| --- | --- | --- |
| 01 · Propose | Generate candidates using the current solution and prior feedback. | Construction rules and parameters |
| 02 · Verify | Check all constraints and score feasible candidates. | Violations or a verified score |
| 03 · Update | Keep better feasible solutions and use failures to guide the next search. | Best solution and reasons for changing the search |
| 04 · Recheck | Independently verify the final solution when the budget runs out. | Reproducible configuration, score and evaluation count |

**How feedback changed the 29D search.** Place the central sphere at the origin and normalize each neighbor's position to a unit vector. The dot product of any two distinct vectors must be at most 1/2. In a candidate with 231,736 points, the verifier found 416 pairs above that limit. We revised the selection rule to require pairwise orthogonal auxiliary vectors within each group. The resulting configuration had **231,786 points**. Independent CPU and GPU checks examined every pair and found no violations.
