# Kissing numbers and center coordinates

The figure shows 11D–48D. This page also includes 2D–10D. Each unit direction corresponds to a unit sphere whose center lies twice as far from the origin. The central sphere is omitted.

[Figure (PDF)](kissing-11-48-verified.pdf) · [2D–35D data and verifiers](loopopt-kissing-d02-d35.zip) · [36D–48D starting data](loopopt-kissing-d36-d48.zip) · [45D coordinates and verifier](https://github.com/YUYING07/LoopOPT/releases/download/kissing-45d-7672849/LoopOPT-45D-7672849.zip) · [PackingStar comparison](#packingstar-ps) · [Earlier experiments](earlier-runs.md)

## Public lower bounds

*Known Best uses the higher of [Henry Cohn’s December 29, 2026 lower bounds](https://cohn.mit.edu/kissing-numbers/) and [Alexey Kravatskiy’s 31D–35D results](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim31-35-e8-exchanges) where both are available.*

Gain is the number of points in the archived configuration minus the corresponding reference count. The searches used different starting points and budgets. Matching a published construction establishes feasibility and does not imply optimality.

### Center coordinates in 2D–35D

Each CSV row contains a center of norm 2. **All rows** opens the full CSV on GitHub. **Preview** shows selected rows with their original row numbers. Each ZIP contains every row in its original order.

| Dimension | Known Best | LoopOPT | Gain | Center coordinates | Full CSV |
| ---: | ---: | ---: | ---: | :--- | :--- |
| 2 | 6 | 6 | 0 | [All rows](centers/d02-centers.csv) | [2D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d02.zip) |
| 3 | 12 | 12 | 0 | [All rows](centers/d03-centers.csv) | [3D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d03.zip) |
| 4 | 24 | 24 | 0 | [All rows](centers/d04-centers.csv) | [4D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d04.zip) |
| 5 | 40 | 40 | 0 | [All rows](centers/d05-centers.csv) | [5D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d05.zip) |
| 6 | 72 | 72 | 0 | [All rows](centers/d06-centers.csv) | [6D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d06.zip) |
| 7 | 126 | 126 | 0 | [All rows](centers/d07-centers.csv) | [7D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d07.zip) |
| 8 | 240 | 240 | 0 | [All rows](centers/d08-centers.csv) | [8D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d08.zip) |
| 9 | 306 | 306 | 0 | [All rows](centers/d09-centers.csv) | [9D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d09.zip) |
| 10 | 510 | 510 | 0 | [All rows](centers/d10-centers.csv) | [10D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d10.zip) |
| 11 | 604 | 604 | 0 | [All rows](centers/d11-centers.csv) | [11D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d11.zip) |
| 12 | 841 | 841 | 0 | [All rows](centers/d12-centers.csv) | [12D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d12.zip) |
| 13 | 1,154 | 1,154 | 0 | [All rows](centers/d13-centers.csv) | [13D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d13.zip) |
| 14 | 1,932 | 1,932 | 0 | [All rows](centers/d14-centers.csv) | [14D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d14.zip) |
| 15 | 2,564 | 2,564 | 0 | [All rows](centers/d15-centers.csv) | [15D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d15.zip) |
| 16 | 4,320 | 4,320 | 0 | [Preview](centers/d16-preview.csv) | [16D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d16.zip) |
| 17 | 5,730 | 5,730 | 0 | [Preview](centers/d17-preview.csv) | [17D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d17.zip) |
| 18 | 8,358 | 8,358 | 0 | [Preview](centers/d18-preview.csv) | [18D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d18.zip) |
| 19 | 12,460 | 12,460 | 0 | [Preview](centers/d19-preview.csv) | [19D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d19.zip) |
| 20 | 19,448 | 19,448 | 0 | [Preview](centers/d20-preview.csv) | [20D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d20.zip) |
| 21 | 31,560 | 31,560 | 0 | [Preview](centers/d21-preview.csv) | [21D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d21.zip) |
| 22 | 49,896 | 49,896 | 0 | [Preview](centers/d22-preview.csv) | [22D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d22.zip) |
| 23 | 93,150 | 93,150 | 0 | [Preview](centers/d23-preview.csv) | [23D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d23.zip) |
| 24 | 196,560 | 196,560 | 0 | [Preview](centers/d24-preview.csv) | [24D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d24.zip) |
| 25 | 197,601 | 197,601 | 0 | [Preview](centers/d25-preview.csv) | [25D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d25.zip) |
| 26 | 201,236 | 201,236 | 0 | [Preview](centers/d26-preview.csv) | [26D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d26.zip) |
| 27 | 210,108 | 210,108 | 0 | [Preview](centers/d27-preview.csv) | [27D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d27.zip) |
| 28 | 225,072 | 225,072 | 0 | [Preview](centers/d28-preview.csv) | [28D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d28.zip) |
| 29 | 232,936 | 232,936 | 0 | [Preview](centers/d29-preview.csv) | [29D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d29.zip) |
| 30 | 249,860 | 249,860 | 0 | [Preview](centers/d30-preview.csv) | [30D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d30.zip) |
| 31 | 277,606 | 277,606 | 0 | [Preview](centers/d31-preview.csv) | [31D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d31.zip) |
| 32 | 431,840 | 431,840 | 0 | [Preview](centers/d32-preview.csv) | [32D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d32.zip) |
| **33** | 442,386 | **442,530** | **+144** | [Preview](centers/d33-preview.csv) | [33D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d33.zip) |
| **34** | 456,470 | **456,534** | **+64** | [Preview](centers/d34-preview.csv) | [34D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d34.zip) |
| **35** | 482,028 | **482,204** | **+176** | [Preview](centers/d35-preview.csv) | [35D ZIP](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d35.zip) |

The 34 files contain **3,837,440 centers**. Use the [exact data and verifiers](loopopt-kissing-d02-d35.zip) to check contacts at 60°.

### Compact configurations in 36D–48D

The [compact data archive](loopopt-kissing-d36-d48.zip) contains the public starting configurations, including the original 45D construction. The [separate 45D package](https://github.com/YUYING07/LoopOPT/releases/download/kissing-45d-7672849/LoopOPT-45D-7672849.zip) contains the improved coordinates and exact verifier. Normalize each direction in its specified metric and multiply by two to recover sphere centers.

| Dimension | Known Best | Archived points | Gain | Construction |
| ---: | ---: | ---: | ---: | :--- |
| 36 | 538,136 | 538,136 | 0 | [Signed octads](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim35-37-octad-rebuild) |
| 37 | 601,356 | 601,356 | 0 | [Octad exchange](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim37-two-octad-extension) |
| 38 | 711,036 | 711,036 | 0 | [Projected line](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim38-projected-line) |
| 39 | 951,700 | 951,700 | 0 | [Sign layers](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim38-40-projective-sign-layers) |
| 40 | 1,355,696 | 1,355,696 | 0 | [Two projective lines](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim38-40-two-projective-lines) |
| 41 | 1,460,160 | 1,460,160 | 0 | [Affine section and exchange](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim41-42-neighbor-exchanges) |
| 42 | 1,994,382 | 1,994,382 | 0 | [Eighteen families](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim42-eighteen-families) |
| 43 | 2,947,230 | 2,947,230 | 0 | [Coupled displacements](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim43-coupled-displacements) |
| 44 | 4,940,978 | 4,940,978 | 0 | [Rotated section](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim43-45-wider-exchanges) |
| 45 | 7,672,846 | **7,672,849** | **+3** | [LoopOPT construction and verification](45D/README.md) · [ZIP](https://github.com/YUYING07/LoopOPT/releases/download/kissing-45d-7672849/LoopOPT-45D-7672849.zip) |
| 46 | 13,387,797 | 13,387,797 | 0 | [Rational heads](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim41-46-p48-heads) |
| 47 | 23,766,960 | 23,766,960 | 0 | [Pless lattice section](loopopt-kissing-d36-d48.zip) |
| 48 | 52,416,000 | 52,416,000 | 0 | [Pless lattice shell](loopopt-kissing-d36-d48.zip) |

In 45D, LoopOPT extended [Kravatskiy’s nine-group construction](https://github.com/alexlegeartis/KissingNumbers/tree/67c6e384f2daab9614de948d7a1f05c0234ee72e/verifications/improved/dim45-nine-movable-groups) by three points. We confirmed the reference of 7,672,846 in [Cohn’s table](https://cohn.mit.edu/kissing-numbers/) on December 30, 2026. The [exact verifier](45D/README.md) checked all 29,436,302,051,976 unordered pairs in the new configuration and found no violation.

## Changes in 31D–35D

[The historical comparison](kissing-before-cohn-update-2026-12-29.png) compares the first LoopOPT results with the bounds listed before Henry Cohn updated his table at about 2 p.m. Beijing time on December 29, 2026. The last column compares the archived count with that earlier snapshot. In 31D, LoopOPT first added eight points. The current archive uses Kravatskiy’s later public construction with eight more points.

| Dimension | Before LoopOPT | First LoopOPT result | Archived count | Change from earlier bound |
| ---: | ---: | ---: | ---: | ---: |
| 31 | 277,590 | 277,598 | 277,606 | +16 |
| 32 | 431,824 | 431,840 | 431,840 | +16 |
| 33 | 439,490 | 442,370 | 442,530 | +3,040 |
| 34 | 455,110 | 456,454 | 456,534 | +1,424 |
| 35 | 481,100 | 481,996 | 482,204 | +1,104 |

In 32D–35D we started from the first verified LoopOPT configurations. We exchanged groups of 16 points, following chains of conflicts to find compatible replacements. We then used branch and bound to refill small neighborhoods, exploring up to 384 nodes per search. This last step added another 16 points in 34D. The 32D count stayed at 431,840. Later exchanges added 64 more points in 35D, bringing the total to 482,204.

For each new configuration, the block verifier checked a squared norm of 32 and a maximum inner product of 16 between distinct points. Independent integer checks found no violations among **97,916,179,185 pairs in 33D**, **104,211,418,311 in 34D** and **116,260,107,706 in 35D**. The [exact archive](loopopt-kissing-d02-d35.zip) includes the integer coefficients, reconstruction code and verification logs.

## PackingStar (PS)

The archived configurations have more points in all seven dimensions reported in the [PackingStar paper, Table 1](https://arxiv.org/html/2511.13391v5#Sx3.T1) for ordinary kissing numbers. Their counts also exceed all six entries in the [November 11, 2026 repository update](https://github.com/CDM1619/PackingStar/tree/48cb5216d93ba661f6dc67ca13c28917b8a8e2b5#ongoing-update). The figure uses the paper value for 25D and the updated counts for 26D–31D. Neither source gives a 32D–35D comparison.

| Dimension | PS paper | PS update | Archived count | Gain vs. paper | Gain vs. update |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 25 | 197,056 | — | [**197,601**](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d25.zip) | +545 | — |
| 26 | 198,550 | 201,180 | [**201,236**](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d26.zip) | +2,686 | +56 |
| 27 | 200,044 | 209,862 | [**210,108**](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d27.zip) | +10,064 | +246 |
| 28 | 204,520 | 222,104 | [**225,072**](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d28.zip) | +20,552 | +2,968 |
| 29 | 209,496 | 231,774 | [**232,936**](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d29.zip) | +23,440 | +1,162 |
| 30 | 220,440 | 247,992 | [**249,860**](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d30.zip) | +29,420 | +1,868 |
| 31 | 238,350 | 251,254 | [**277,606**](https://github.com/YUYING07/LoopOPT/raw/refs/heads/main/assets/kissing-numbers/centers/d31.zip) | +39,256 | +26,352 |

The 13D rational case is separate. PackingStar reports 1,146 points under the rationality constraint. The archive contains 1,154 rational unit vectors, eight more than PS and equal to the public lower bound for unrestricted 13D configurations.

## Search and verification

The first 25D–31D searches used public configurations as starting points. The gain over PackingStar includes any advantage already present in those starting points. In 25D–30D the point counts remained unchanged. In 31D the search added eight points to the 277,590-point starting configuration.

We used Codex in the Astra proposal role. After each round, the next proposal used the scores and constraint violations from previous trials. In the earlier search, we tested 11,520 starting directions for adding a point and screened 4,019,767 candidate directions for exchanges. We also moved groups of points together. Only configurations that passed verification entered the archive.

| Dimension | Starting count | Verified count | Added points | What we checked |
| ---: | ---: | ---: | ---: | --- |
| [12](https://arxiv.org/abs/2606.18984) | 841 | 841 | 0 | All 353,220 pairs passed. The best 842-point trial still had 10,458 pairs below 60°. |
| [26](https://github.com/k-nic/KissingNumbers/tree/fde032ddd235aa146bfc1ad37e8f46ba8250c08c/version3/certificates/dim26) | 201,236 | 201,236 | 0 | We adjusted 229 directions and checked all 46,056,709 pairs involving them. No split or insertion passed at 201,237 points. |

A smaller maximum cosine means a larger minimum angle. In 12D, the maximum fell from **0.499999938865** to **0.499999927068**. In 26D it fell from 0.499999939933 to 0.499999170826 for pairs involving the adjusted directions. The other 201,007 directions still include exact 60° contacts, so the overall 26D maximum remains 0.5.

### How the 31D search gained eight points

In 31D, we started from [Kravatskiy’s order-seven construction](https://github.com/alexlegeartis/KissingNumbers/tree/de3e44d961d94798916849defe1ae330709b1f6d/verifications/improved/dim31-sevenfold-rematching). We optimized two types of point groups together. Dropping 19 groups of 16 points freed space for 39 more groups of eight, a net gain of **39 × 8 − 19 × 16 = 8**. Independent integer checks examined all **38,530,186,003** pairs and found no angle below 60°.
