# Exam map: every past paper in the compilation (not published)

Source: `raw/exams/All_Exams_2012_2026.pdf` (300 pages), cited as `[EXAMS pN]`. Built 2026-11-29 from the typed text (pp1–46, 73–88, 283–300) and from page renders of the scans. Chapter numbers follow `notes/chapter-plan.md` §A6. Question texts below are one-line paraphrases; official answers are summarised ("hw" = handwritten by the lecturer). For multiple choice, the letters are the ticked boxes (or, for the 2025 papers, the letters handwritten in the cover answer table: vector handwriting that text extraction misses).

> **Rendering note for later agents.** Pages 137–282 are stored rotated (or as landscape scans). The 6-up contact sheets in `raw/_extracted/.../sheet-NN.png` clip these pages to about half. Render them with `page.get_pixmap()` (pymupdf applies the rotation) or `tools/extract.py --page`, not from the sheets.

## 1. Papers

45 papers, 5 Nov 2012 – 5 Nov 2025 (the 2021 exam has three versions, mapped once). 43 carry official answers of some kind; 2 have none (the two 2015 re-dos). 'Open' = worked open questions; 'MCQ + short' = multiple choice with tick boxes plus a few short written answers. All papers total 20 points except where noted. The ID (year-kind, p = partial, r = re-do, m1/m2 = MAP, m1r/m2r = MAP re-do) is used in §3 and §4.

| # | ID | Pages | Date | Kind | Duration | Format | Answers | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | 2012-p1 | 1–9 | 2012-11-05 | 1st partial | 1h45 | open | typed |  |
| 2 | 2012-p2 | 10–16 | 2012-12-17 | 2nd partial | 1h45 | open | typed |  |
| 3 | 2013-final | 17–30 | 2013-01-07 | final (two 10-pt parts) | 1h30+1h30 | open | typed | Part A = 1st-partial material (pp17–23), Part B = 2nd-partial material (pp24–30); points out of 10 per part |
| 4 | 2013-p1 | 31–39 | 2013-11-04 | 1st partial | 1h45 | open | typed |  |
| 5 | 2013-p2 | 40–46 | 2013-12-16 | 2nd partial | 1h45 | open | typed |  |
| 6 | 2014-r1 | 47–52 | 2014-01-14 | re-do of 1st partial | 1h30 | open | handwritten |  |
| 7 | 2014-r2 | 53–58 | 2014-01-14 | re-do of 2nd partial | 1h30 | open | handwritten |  |
| 8 | 2014-p1 | 59–66 | 2014-10-24 | 1st partial | 1h45 | open | handwritten |  |
| 9 | 2014-p2 | 67–72 | 2014-12-15 | 2nd partial | 1h45 | open | handwritten (mostly pointers) |  |
| 10 | 2015-r1 | 73–80 | 2015-01-24 | 1st re-do | 1h30 | open | none |  |
| 11 | 2015-r2 | 81–88 | 2015-01-24 | 2nd re-do | 1h30 | open | none |  |
| 12 | 2015-p1 | 89–94 | 2015-10-19 | 1st partial | 1h30 | open | handwritten |  |
| 13 | 2015-p2 | 95–100 | 2015-12-07 | 2nd partial | 1h30 | open | handwritten |  |
| 14 | 2016-r1 | 101–107 | 2016-01-28 | 1st re-do | 1h15 | open | handwritten |  |
| 15 | 2016-r2 | 108–115 | 2016-01-25 | 2nd re-do | 1h15 | open | handwritten |  |
| 16 | 2016-p1 | 116–121 | 2016-10-24 | 1st partial | 1h30 | open | handwritten |  |
| 17 | 2016-p2 | 122–127 | 2016-12-12 | 2nd partial | 1h30 | open | handwritten |  |
| 18 | 2017-r2 | 128–132 | 2017-01-07 | 2nd re-do | 1h30 | open | handwritten |  |
| 19 | 2017-r1 | 133–136 | 2017-01-07 | 1st re-do | 1h30 | open | handwritten |  |
| 20 | 2017-p1 | 137–142 | 2017-10-23 | 1st partial | 1h30 | open | handwritten |  |
| 21 | 2017-p2 | 143–149 | 2017-12-11 | 2nd partial | 1h30 | open | handwritten | Section II shows only 2.2 (header corrected to 4.5 pts) |
| 22 | 2018-r1 | 150–155 | 2018-01-08 | 1st re-do | 1h15 | open | handwritten |  |
| 23 | 2018-r2 | 156–162 | 2018-01-08 | 2nd re-do | 1h30 | open | handwritten |  |
| 24 | 2019-p1 | 163–168 | 2019-10-22 | 1st partial | 1h30 | open | handwritten |  |
| 25 | 2019-p2 | 169–174 | 2019-12-16 | 2nd partial | 1h30 | open | handwritten | Section II shows only 2.2 |
| 26 | 2020-r1 | 175–180 | 2020-01-20 | 1st re-do | 1h15 | open | pointers | All answers say 'same as the 2017 partial' |
| 27 | 2020-r2 | 181–185 | 2020-01-20 | 2nd re-do | 1h15 | open | handwritten/pointers | Section II shows only 2.2 |
| 28 | 2021-exam | 186–203 | 2021-11-25 | exam (versions A pp186–191, B pp192–197, C pp198–203) | 1h15 | MCQ + 1 open | ticked boxes + handwritten | Same questions in A/B/C with permuted options; mapped from Version C (the only one with the I.1 answer) |
| 29 | 2022-exam | 204–211 | 2022-02-23 | exam ("Part 1", Version A) | 1h | MCQ + 1 open | ticked boxes + handwritten |  |
| 30 | 2022-m1 | 212–217 | 2022-10-17 | MAP 1 | 30m | MCQ + short | ticked boxes + handwritten |  |
| 31 | 2022-m2 | 218–223 | 2022-10-31 | MAP 2 | 30m | MCQ + short | ticked boxes + handwritten | Includes a 'Solving MILP' (cuts) group |
| 32 | 2022-m1r | 224–229 | 2022-11-14 | MAP 1 re-do | 30m | MCQ + short | ticked boxes + handwritten |  |
| 33 | 2022-m2r | 230–235 | 2022-11-14 | MAP 2 re-do | 30m | MCQ + short | ticked boxes + handwritten |  |
| 34 | 2023-m1 | 236–240 | 2023-10-11 | MAP 1 | 30m | MCQ + short | ticked boxes + handwritten |  |
| 35 | 2023-m1r | 241–245 | 2023-11-06 | MAP 1 re-do | 30m | MCQ + short | ticked boxes + handwritten |  |
| 36 | 2023-m2 | 246–250 | 2023-10-25 | MAP 2 | 30m | MCQ + short | ticked boxes + handwritten |  |
| 37 | 2023-m2r | 251–255 | 2023-11-06 | MAP 2 re-do | 30m | MCQ + short | ticked boxes + handwritten |  |
| 38 | 2024-m1 | 256–260 | 2024-10-04 | MAP 1 (Version A) | 30m | MCQ + short | ticked boxes + handwritten |  |
| 39 | 2024-m1r | 261–265 | 2024-11-06 | MAP 1 re-do (Version A) | 30m | MCQ + short | ticked boxes + handwritten |  |
| 40 | 2024-m2 | 266–271 | 2024-10-22 | MAP 2 (Version A) | 30m | MCQ + short | ticked boxes + handwritten | Includes a 'Solving MILP' group; no heuristics |
| 41 | 2024-m2r | 272–276 | 2024-11-06 | MAP 2 re-do | 30m | MCQ + short | ticked boxes + handwritten |  |
| 42 | 2025-m1 | 277–282 | 2025-10-03 | MAP 1 (Version A) | 30m | MCQ + short | answer table on cover + handwritten | Boxes not ticked; letters written in the cover table |
| 43 | 2025-m2 | 283–288 | 2025-10-20 | MAP 2 (Version A) | 30m | MCQ + short | answer table on cover (hw letters) |  |
| 44 | 2025-m1r | 289–294 | 2025-11-05 | MAP 1 re-do (Version A) | 30m | MCQ + short | answer table on cover + hw short answers p290–291 |  |
| 45 | 2025-m2r | 295–300 | 2025-11-05 | MAP 2 re-do (Version A) | 30m | MCQ + short | answer table on cover (hw letters) |  |

**Not in the compilation:** academic years 2018/19 (nothing between 8 Jan 2018 and 22 Oct 2019) and 2020/21 (nothing between 20 Jan 2020 and 25 Nov 2021). The 2021/22 year has a single exam (Nov 2021) and a February 2022 exam instead of partials. MAPs (30 min) start in 2022/23.

**Format eras.** 2012–2014: two 1h45 partials (20 pts, 4 groups) + re-dos/final, open questions. 2015–2020: partials 1h30, re-dos 1h15–1h30, open questions; the 1st partial is always modelling + graphical B&B + Gomory cut, the 2nd partial a modelling question + networks + multi-objective (+ metaheuristics). 2021–Feb 2022: one exam covering everything, MCQ booklet. 2022/23 onward: MAP 1 (modelling + solving MILP) and MAP 2 (networks + multi-objective + heuristics, in 2022 and 2024 also a small 'solving MILP' group with cuts), 30 min, MCQ with wrong-answer deductions inside each group, plus short written answers [EXAMS p213], [EXAMS p284].

## 2. Questions per paper

Columns: Q = number as printed · Pts · Ch = chapter(s) from §A6 (first = main) · Type = pattern code from §3.2 · Question · Official answer.

### 1. 2012-p1 · 2012-11-05 · 1st partial · pp1–9

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 7 | model | Team selection by weighted votes (members give scores k_l to candidates): build a BILP | typed model with x_ijl binaries |
| 1.2 | 2 | 8 | logic | Linearise a fractional objective (2+8x1+6x2)/(1+2x1+3x2) with binary x | α with z_i = αx_i via big-M (M=16) |
| 2.1 | 4 | 10,2 | bb | Graphical B&B, best-bound node selection; alternative optimum? | root 55/3 at (11/3,0); optimum z=15 at (3,0) |
| 3.1 | 4 | 11,6 | gomory | Gomory cut from the x2=3/2 row of an optimal tableau, then dual simplex | cut −¼x3 −¼x4 + x5 = −½ (x2 ≤ 1 in x-space) |
| 3.2 | 2 | 11 | prep | Preprocessing: implications of x1=1 in a 0-1 system, add valid inequalities | x1=1 ⇒ x4=1 ⇒ x2=0; x1=1 ⇒ x3=0 |
| 4.1 | 5 | 12 | mcnf | Min-cost flow with initial solution: optimality check by primal network simplex, next iteration | π computed from tree arcs; not optimal; one pivot shown |

### 2. 2012-p2 · 2012-12-17 · 2nd partial · pp10–16

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 7 | model | 0-1 LP for the minimum k-cluster sum problem | typed model |
| 2.1 | 3 | 14 | assign | 4x4 assignment by the Hungarian algorithm | (1,2),(2,4),(3,3),(4,1); cost 275 |
| 2.2 | 3.5 | 9 | dp | Knapsack by DP: max 9x1+8x2+5x3+6x4, weights 1,4,2,3, capacity 5 | labelled DP graph; z*=17 (items 1,2) |
| 3.1 | 4 | 15,12 | monet | Bi-objective network simplex: check optimum of objective 2, move to next efficient solution, is it the last? | z¹=(340,291) optimal for obj 2, not for obj 1; pivot shown |
| 3.2 | 2 | 15 | achv | Achievement (reference-point) function: meaning, linearisation, two properties | typed explanation + the two efficiency properties |
| 4.1 | 4 | 16 | meta | Genetic algorithm on a knapsack: population 8, 3 parents, 6 children, 2 mutations | typed worked generation |

### 3. 2013-final · 2013-01-07 · final (two 10-pt parts) · pp17–30

*Part A = 1st-partial material (pp17–23), Part B = 2nd-partial material (pp24–30); points out of 10 per part.*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| A1.1 | 1.5 | 8 | logic | p=4 contiguous ones among n=10 binaries: BILP | 7 auxiliary binaries y_i with big-M pairs |
| A1.2 | 1 | 8 | logic | Linearise an objective and constraint containing max{x1,x2} | α ≥ x1, α ≥ x2 style reformulation with binaries |
| A2.1 | 2.5 | 10,2 | bb | Graphical B&B, branch first on x2, best bound | root 10.56 at (2.22,5.56); optimum z=10 at (1,6) |
| A3.1 | 2.5 | 11 | cut | Chvátal–Gomory cuts with two given multiplier vectors; new LP optimum graphically | x2 ≤ 3 and x1+x2 ≤ 8 |
| A4.1 | 2.5 | 14 | mst | Kruskal MST on an undirected network + BILP model | edges {1,2},{1,3},{2,4},{4,5}; cost 8; cycle-elimination model |
| B1.1 | 2 | 7,8 | model | MILP minimising the number of unsatisfied equations of Ax=b | typed model with deviation variables and binaries |
| B2.1 | 2 | 13 | maxflow | Max flow 1→7 by Ford–Fulkerson from a given flow; max-flow/min-cut | flow 15; cut (2,5),(4,5),(6,5),(6,7) = 15 |
| B3.1 | 2 | 15,4 | molp | Bi-objective LP: all efficient solutions by the bi-objective simplex | typed tableaux (z1*=20, z2*=40) |
| B3.2 | 2 | 15,13 | mosp | Three-criteria shortest path 1→5 by a Dijkstra extension | typed label list |
| B4.1 | 2 | 15 | achv | Achievement function: meaning, linearisation, two properties (same as 2012-p2 3.2) | typed |

### 4. 2013-p1 · 2013-11-04 · 1st partial · pp31–39

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 7 | model | Rebuild a soccer league table (7 columns) as an integer model | typed model (home/away variables) |
| 1.2 | 2 | 8 | logic | Linearise xy with x binary, y free | z: Lx ≤ z ≤ Ux, y+U(x−1) ≤ z ≤ y+L(x−1) |
| 2.1 | 4 | 10,2 | bb | Graphical B&B, branch first on x1; alternative optimum? | root 40.83; optimum z=35 at (3,4) and (4,3) |
| 3.1 | 4 | 11,6 | gomory | Gomory cut from the x2=41/12 row + dual simplex | cut −7/24 x4 − 23/24 x5 + x6 = −5/12 |
| 3.2 | 2 | 11 | prep | Preprocessing: implications of x1=1 (same system as 2012-p1) | x1=1 ⇒ x4=1 ⇒ x2=0; x1=1 ⇒ x3=0 |
| 4.1 | 5 | 12 | mcnf | Min-cost flow: network-simplex optimality check, next iteration | solution is optimal |

### 5. 2013-p2 · 2013-12-16 · 2nd partial · pp40–46

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 8 | logic | Infeasible system: MILP choosing the fewest constraints to drop (minimal infeasible set) | typed model with binaries and big-M |
| 2.1 | 3 | 12 | mcnf | Min-cost flow by the negative-circuit algorithm in the residual network | typed residual networks |
| 2.2 | 3.5 | 13 | maxflow | Max flow 1→7 by Ford–Fulkerson + min cut and its meaning | cut {(5,6),(6,7)}, capacity 11 = max flow |
| 3.1 | 3 | 15,13 | mosp | Label-setting algorithm: all efficient paths from node 1 (multi-criteria) | labels drawn on figure (p45) |
| 3.2 | 3.5 | 15 | supp | Explain weighted sums with dichotomic search and the ε-constraint method, pros and cons | pointer to lectures only |
| 4.1 | 4 | 16 | meta | Simulated annealing for a knapsack: encoding, moves, temperature, small example | typed worked iterations |

### 6. 2014-r1 · 2014-01-14 · re-do of 1st partial · pp47–52

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 7,8 | model | Technology choice with fixed + variable costs and capacities: MILP | hw fixed-charge model |
| 1.2 | 2 | 8 | logic | Two ways to linearise min 5x1+2\|x2\| | hw: max{α,−α} and α⁺−α⁻ splits |
| 2.1 | 4 | 10,2 | bb | Graphical B&B: max 5x1+8x2, x1+x2≤6, 5x1+9x2≤45; alternative optimum? | hw tree; optimum z=40 at (0,5) |
| 3.1 | 4 | 11,6 | gomory | Gomory cut from x2=4/5 row + dual simplex, then a second cut (section header says 7 pts) | hw tableaux and both cuts |
| 4.1 | 4 | 12 | mcnf | Min-cost flow: network-simplex optimality check, next iteration | not optimal; (1,3) enters, (3,4) leaves, Δ=2; cost 138→132 |

### 7. 2014-r2 · 2014-01-14 · re-do of 2nd partial · pp53–58

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 7 | model | Computer wiring: combinatorial model (TSP) | hw TSP with MTZ subtour constraints |
| 2.1 | 3 | 14 | assign | 4x4 assignment by Hungarian algorithm | hw; cost 15 |
| 2.2 | 3.5 | 14 | transp | Transportation by Dantzig's (u-v) method from a given initial solution | hw; 96 000 → x33 enters, x34 leaves → 92 000 optimal (PDF comments correct the handwritten 222 000 → 218 000) |
| 3.1 | 3 | 15,4 | molp | Bi-objective LP efficient solutions by bi-objective simplex | hw; efficient points (2,5),(6,2),(9,0); E = two edges |
| 3.2 | 3.5 | 15 | achv | Explain weighted sums (dichotomic), ε-constraint and achievement functions | "see past exams" |
| 4.1 | 4 | 16 | meta | Simulated annealing and tabu search for a knapsack | hw outline (TS: best in N(x), tabu list) |

### 8. 2014-p1 · 2014-10-24 · 1st partial · pp59–66

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 7 | model | n-queens as a feasibility BILP | hw model (rows, columns, diagonals) |
| 1.2 | 2 | 8 | logic | Linearise xy with x binary, y free | hw bounds L,U formulation |
| 2.1 | 4 | 10,2 | bb | CPLEX use + graphical B&B: max 6x1+5x2, 3x1+2x2≤12, 9x1+11x2≤45, branch x1 | hw tree; optimum z=24 at (4,0) |
| 3.1 | 4 | 11,6 | gomory | Gomory cut from x1=8/3 row + dual simplex (max 2x1+5x2) | hw: cut −⅔x3 −⅓x4 + x5 = −⅔; new optimum z=11 |
| 3.2 | 2 | 11 | prep | Preprocessing a MILP: implications of x1=x2=x3=0 | hw implication table |
| 4.1 | 5 | 12 | mcnf | Min-cost flow: network-simplex optimality check, next iteration | hw; (2,6) enters; cost 407→373 |

### 9. 2014-p2 · 2014-12-15 · 2nd partial · pp67–72

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 7,8 | model | Linear model for 'max jobs on time, weight bound' scheduling | pointer to lecture 9 + hints |
| 2.1 | 3 | 12 | mcnf | Min-cost flow by negative-circuit algorithm (2 iterations) + CPLEX | hw; cycle (6,3),(3,2),(2,6), value −17, Δ=2; 407→373 |
| 2.2 | 3.5 | 14 | assign | 4x4 assignment by Hungarian algorithm | hw; cost 30 |
| 3.1 | 3 | 15,13 | mosp | Label-setting: all efficient paths from node 1 | "see 16 Dec 2013, costs reversed" |
| 3.2 | 3.5 | 15 | achv | Achievement functions: explain, pros and cons | "see past exams" |
| 4.1 | 4 | 16 | meta | SA and tabu search for MST with side constraints | "see Hillier & Lieberman" |

### 10. 2015-r1 · 2015-01-24 · 1st re-do · pp73–80

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 8,2 | logic | Feasible region = union of three constraint sets: graph it, then MILP (either-or) | — |
| 1.2 | 2 | 8 | intvar | Write an integer 0≤x≤u with binary variables | — |
| 2.1 | 4 | 10,2 | bb | CPLEX use + graphical B&B, branch x1 first | — |
| 3.1 | 4 | 11,6 | gomory | Gomory cut from x1=8/3 row + dual simplex | — |
| 3.2 | 2 | 11 | prep | Preprocessing a small BIP (Williams): simplify, conclusions | — |
| 4.1 | 5 | 12,5 | mcnf | Min-cost flow: network simplex starting with π1=5 (why allowed), + primal LP model | — |

### 11. 2015-r2 · 2015-01-24 · 2nd re-do · pp81–88

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 7,8 | model | Linear version of the 'max jobs on time' scheduling problem (3-task example) | — |
| 2.1 | 3 | 12 | mcnf | Optimality check by network simplex and by negative circuit; CPLEX for MCNF | — |
| 2.2 | 3.5 | 14 | assign | Unbalanced assignment (extra worker, one forbidden machine) by Hungarian | — |
| 3.1 | 3 | 15,13 | mosp | Label-setting: all efficient paths, 4 criteria | — |
| 3.2 | 3.5 | 15 | supp | Explain weighted-sum and ε-constraint methods, pros and cons | — |
| 4.1 | 4 | 16 | meta | SA for MST with side constraints | — |

### 12. 2015-p1 · 2015-10-19 · 1st partial · pp89–94

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 8 | logic | Linearise a piecewise-linear (concave) cost f(x) with 3 pieces | hw λ/z formulation with binaries |
| 1.2 | 2.5 | 8 | intvar | x in a union of disjoint intervals: linearise | hw: Σ l_j y_j ≤ x ≤ Σ u_j y_j, Σ y_j = 1 |
| 2.1 | 7 | 10,2 | bb | CPLEX use + graphical B&B: max 6x1+5x2, 1.5x1+x2≤6, 9x1+11x2≤45 | hw tree; integer optimum at node 6 (z=24) |
| 3.1 | 7 | 11,6 | gomory | Gomory cut from x2=5/2 row + dual simplex (max x1+4x2); draw cut | hw: −⅙s1 −⅚s2 ≤ −½ |

### 13. 2015-p2 · 2015-12-07 · 2nd partial · pp95–100

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 2.5 | 7 | model | Uncapacitated facility location MILP | hw model |
| 2.1 | 4 | 12 | mcnf | Is a given min-cost flow optimal? (network simplex or negative circuit) | hw; not optimal |
| 2.2 | 4 | 9 | dp | Knapsack by DP: max 5x1+6x2+8x3+9x4, weights 4,1,3,3, cap 5 | hw graph; z*=15, x*=(0,1,0,1) |
| 3.1 | 4 | 15 | molp | Bi-objective LP: efficient set graphically + non-dominated extreme vectors | hw; z=(3,6),(10,4),(19,−2),(23,−10); 3 efficient edges |
| 3.2 | 3.5 | 15 | achv | Augmented Tchebycheff achievement function: meaning, linearise, properties | "see lectures/notes" |
| 4.1 | 2 | 16 | meta | Encode 8, 9, 10 in 4-bit binary and Gray code; why Gray | 1100, 1101, 1111 |

### 14. 2016-r1 · 2016-01-28 · 1st re-do · pp101–107

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 7 | model | Edge chromatic number as a BIP | hw model |
| 1.2 | 2.5 | 8 | logic | Linearise a model with absolute values \|·\| (free variable shift) | hw |
| 2.1 | 7 | 10,2 | bb | CPLEX use + graphical B&B: max 2x1+x2, x1−x2≤5, 4x1+3x2≤10, branch x1 | hw tree; optimum z=4 at (2,0); (1,2) is a second optimum (Claude) |
| 3.1 | 7 | 11,6 | gomory | Gomory cut from x1=5/2 row + dual simplex; draw cut | hw: −¾x2 −¼s2 + s3 = −½; new LP z=14/3 |

### 15. 2016-r2 · 2016-01-25 · 2nd re-do · pp108–115

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3 | 7 | model | TSP formulation + two application areas | hw MTZ model |
| 2.1 | 5 | 12 | mcnf | Optimality check by negative-circuit algorithm | not optimal; cycle (4,2),(2,3),(3,4), value −7 |
| 2.2 | 4 | 14 | assign | 4x4 assignment (Hungarian) | hw; cost 680 |
| 3.1 | 3.5 | 15 | molp | Bi-objective LP: efficient set (decision space) and non-dominated set graphically | hw; E = edge AB, N = A'B' |
| 3.2 | 4.5 | 15 | achv | Achievement function: meaning, linearise, properties | "see past exams and lectures" |

### 16. 2016-p1 · 2016-10-24 · 1st partial · pp116–121

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 7 | model | Cable-trench problem (spanning tree, trench + cable cost) as ILP | hw flow-based model |
| 1.2 | 2.5 | 8 | logic | Linearise min of three linear functions (min-min) | hw: α ≥ f_l − M(1−y_l), Σy=… |
| 2.1 | 7 | 10,2 | bb | CPLEX use + graphical B&B: max −x1+4x2 (3 constraints) | hw tree; optimum at node 9 |
| 3.1 | 7 | 11,6 | gomory | Gomory cut from x2 row, draw in x-space, dual simplex (name entering/leaving only) | hw cut; new LP (2.77,0.77), z=3.54 |

### 17. 2016-p2 · 2016-12-12 · 2nd partial · pp122–127

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 4 | 7 | model | Set covering 0-1 LP (6 objects, 7 subsets, weights) | hw model |
| 2.1 | 4 | 14 | assign | Assignment by Hungarian, justify | hw; cost 222 |
| 2.2 | 4 | 14 | transp | Transportation: cost of given solution, comment (degenerate, M cell), one Dantzig iteration | hw; cell 13 enters |
| 3.1 | 4 | 15,9 | moknap | Three-objective knapsack by DP + labelling: efficient solutions | N = {(7,10,9),(10,5,12)} |
| 4.1 | 4 | 16 | meta | Which features of SA, TS, GA give intensification and diversification? | hw outline |

### 18. 2017-r2 · 2017-01-07 · 2nd re-do · pp128–132

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 4 | 8 | logic | MILP to check satisfiability of a CNF formula | hw: min α with clause constraints |
| 2.1 | 4 | 13 | maxflow | Max flow 1→6: Ford–Fulkerson optimality check via min cut, else one iteration | hw; cut {(2,4),(3,4)}, capacity 12 |
| 2.2 | 4 | 14 | transp | Transportation: cost of given solution + one Dantzig iteration | hw u-v table, one pivot |
| 3.1 | 4 | 15,13 | mosp | Three-objective path 1→6 by Dijkstra extension | efficient paths 1-2-4-6 and 1-2-5-6 |
| 4.1 | 4 | 16 | meta | SA framework; define diversification/intensification and how SA does them | "see slides" |

### 19. 2017-r1 · 2017-01-07 · 1st re-do · pp133–136

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 7 | model | Uncapacitated facility location MILP (question in Portuguese; big-M linking with M = Σ d_j) | hw model |
| 1.2 | 2.5 | 8 | logic | Linearise the implication f1(x) > b1 ⇒ f2(x) ≤ b2 | hw either-or with big-M |
| 2.1 | 7 | 10,2 | bb | CPLEX use + graphical B&B: max 12x1+16x2, 2x1+3x2≤18, 10x1+7x2≤70, branch x2 | hw tree; optimum z=100 at (3,4) |
| 3.1 | 7 | 11,6 | gomory | Gomory cut from x2 row, x-space cut, dual simplex (max 7x1+10x2) | hw: −7/22 s1 −1/22 s2 + s3 = −½ (x2 ≤ 3) |

### 20. 2017-p1 · 2017-10-23 · 1st partial · pp137–142

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 7,8 | model | Production planning, 5 products, machine hours + logical condition (Galli) | hw model with binaries |
| 1.2 | 2.5 | 8 | logic | Linearise min of three linear functions | hw |
| 2.1 | 7 | 10,2 | bb | Graphical B&B: max 3x1+5x2, 2x1+4x2≤25, x1≤8, 2x2≤10; alternative optima | hw; LP (8,2.25) 35.25; integer optimum z=34 (alternatives) |
| 3.1 | 7 | 11,6 | gomory | Gomory cut from x1 row (max 2x1+3x2), x-space cut, dual simplex | cut ½s1 ≥ ½ ⇔ x1+x2 ≤ 3; new optimum (1,2), z=8 |

### 21. 2017-p2 · 2017-12-11 · 2nd partial · pp143–149

*Section II shows only 2.2 (header corrected to 4.5 pts).*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 4 | 8 | logic | Infeasible system: MILP removing the fewest constraints; variant forbidding a known set | hw model |
| 2.2 | 4.5 | 14 | transp | Transportation with a forbidden route: big-M, NW corner, cost, degeneracy, # basics, one Dantzig iteration | cost 50M+725; degenerate; x13 enters, x23 leaves |
| 3.1 | 4.5 | 15 | molp | Bi-objective pure ILP: efficient set via domination cones, graphically | E = {(2,5),(4,4),(6,3),(8,2),(9,1),(10,0)}; no unsupported |
| 3.2 | 4.5 | 15 | achv | Tchebycheff achievement function: L∞ norms, rationale, linearisation, pros/cons | hw outline |
| 4 | 2.5 | 16 | meta | Criteria for a taxonomy of metaheuristics (give five) | hw list of 10 criteria |

### 22. 2018-r1 · 2018-01-08 · 1st re-do · pp150–155

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 8 | logic | Linearise min Π x_j (product of n binaries) s.t. Ax=b | α ≤ x_j, α ≥ Σx_j − n + 1 |
| 1.2 | 3.5 | 8 | logic | Linearise the implication f1(x) ≤ b1 ⇒ f2(x) ≤ b2 | hw: ε + big-M either-or |
| 2.1 | 8 | 10,2 | bb | CPLEX use + graphical B&B: max 8x1+4.5x2, 2x1+2x2≤14, 12x1+5x2≤60, branch x1 | LP (3.57,3.43) 44 (hw, LP only); integer optimum z=42 (Claude) |
| 3 | 5 | 11 | cut | Preprocessing: three valid inequalities for 3x1+3x2+3x3 ≤ 5 | x1+x2 ≤ 1, x1+x3 ≤ 1, x2+x3 ≤ 1 (hw) |

### 23. 2018-r2 · 2018-01-08 · 2nd re-do · pp156–162

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 2.5 | 15,5 | molp | LP to test whether a given x⁰ is efficient for a MOLP | hw: max Σε_k s.t. z_k(x) − ε_k = z_k(x⁰) |
| 2.1 | 3.5 | 13 | maxflow | Max flow 1→6 by Ford–Fulkerson + max-flow/min-cut | hw; value 4 |
| 2.2 | 3.5 | 13 | sp | Shortest paths from 1 by Bellman–Ford (label correcting) | hw labels |
| 3 | 7 | 15,12 | monet | Bi-objective network flow: optimality for each criterion, efficiency, next efficient solution | z¹=(78,242); entering arc by ratio (2,3) |
| 4 | 3.5 | 16 | meta | SA and TS frameworks and a 5-criteria comparison | "see slides" |

### 24. 2019-p1 · 2019-10-22 · 1st partial · pp163–168

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 7,8 | logic | Fixed-charge objective: sign of k_j, min or max, problem type, MILP | hw fixed-cost model x_j ≤ M y_j |
| 1.2 | 2.5 | 8 | logic | Linearise \|x\| two ways, and xy with x binary, y free | hw |
| 2.1 | 7 | 10,2 | bb | Graphical B&B: max 7x1+3x2, 2x1+5x2≤30, 8x1+3x2≤48; alternative optima | LP (4.41,4.24) 43.59; integer optimum z=42 |
| 3 | 7 | 11,6 | gomory | Gomory cut (same instance as 2017-p1 Q3) | x1+x2 ≤ 3 |

### 25. 2019-p2 · 2019-12-16 · 2nd partial · pp169–174

*Section II shows only 2.2.*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 4 | 14,5 | transp | 3x3 transportation: primal model, dual model, link to reduced costs | "see lecture 7 slides" |
| 2.2 | 4 | 13 | sp | Shortest paths from 1 by Dijkstra (label setting) | hw labels |
| 3.1 | 5 | 15,12 | monet | Primal bi-objective network simplex: optimality per objective, efficiency, next solution | z¹=(276,896); (2,3) enters, Δ=10; z²=(296,816) |
| 3.2 | 4 | 15 | achv | Achievement (Tchebycheff) function: rationale via norms, pros/cons | "see previous exam" |
| 4 | 3 | 16 | meta | GA for TSP: build an offspring from two given parent tours | "see slides" |

### 26. 2020-r1 · 2020-01-20 · 1st re-do · pp175–180

*All answers say 'same as the 2017 partial'.*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 3.5 | 7,8 | model | Production planning (repeat of 2017-p1 1.1) | see 2017-p1 |
| 1.2 | 2.5 | 8 | logic | Linearise max max{…} of three linear functions | as 2017-p1 1.2 (max-max instead of min-min) |
| 2.1 | 7 | 10,2 | bb | Graphical B&B: max 6x1+10x2 on the 2017-p1 constraints | points to the 2017-p1 tree; optimum z=68 (Claude) |
| 3 | 7 | 11,6 | gomory | Gomory cut (repeat of 2017-p1 Q3) | same as partial |

### 27. 2020-r2 · 2020-01-20 · 2nd re-do · pp181–185

*Section II shows only 2.2.*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1.1 | 4 | 14,5 | assign | 3x3 assignment: primal, dual, link to reduced costs | as 2019-p2 1.1 with rhs 1 |
| 2.2 | 4 | 13 | sp | Shortest paths from 1 by Bellman–Ford | hw labels |
| 3.1 | 5 | 15 | molp | Bi-objective ILP: efficient solutions in decision space (cones, domination sets) | E = {(0,0),(0,1),(0,2),(0,3),(1,3),(2,3),(3,3)} |
| 3.2 | 4 | 15 | achv | Achievement function (repeat) | as 2019-p2 |
| 4 | 3 | 16 | meta | GA crossover for TSP (repeat) | as 2019-p2 |

### 28. 2021-exam · 2021-11-25 · exam (versions A pp186–191, B pp192–197, C pp198–203) · pp186–203

*Same questions in A/B/C with permuted options; mapped from Version C (the only one with the I.1 answer).*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| I.1 | 4 | 7,15 | model | Bin packing (boxes into containers): min containers MILP, then a profit objective | x_ij, y_j model; with profit → bi-objective |
| II.1 | 2 | 8 | intvar | Represent x ∈ {0,1,2,3} with binaries | (d): (a) without y1+y2=1 |
| II.2 | 2 | 8 | logic | Objective min min f_l(x): statements | (a) modelled with 0-1 variables |
| II.3 | 1 | 8 | logic | L1-norm problem min‖Ax−b‖₁: statements | (a),(b) |
| II.4 | 1 | 11 | cut | What is a cut? | (b),(c): Chvátal–Gomory; separates MILP optimum from LP optimum |
| II.5 | 1 | 6 | lptheory | When is the dual simplex used? | (d) optimality holds, feasibility does not |
| III.1 | 1 | 13 | sp | Bellman–Ford statements | (d) shortest paths from one vertex to all |
| III.2 | 1 | 14 | assign | Hungarian algorithm statements | (b) at most one framed zero per row/column |
| III.3 | 1 | 14 | mst | What does Kruskal solve? | (d) none of the listed: MST |
| IV.1 | 1.5 | 15,12 | monet | Bi-objective network simplex: entering-arc rule | (a) max ratio \|c̄²/c̄¹\| over arcs not optimal for obj 2 |
| IV.2 | 1.5 | 15 | supp | ε-constraint statements | (c) finds some non-dominated vectors in MOLP |
| V.1 | 1.5 | 16 | meta | SA and TS statements | (a),(b),(c),(d) in Version C, whose (a)/(b) read "are not …"; Version A words (a)/(b) positively, so its key is (c),(d) [EXAMS p191] |
| V.2 | 1.5 | 16 | meta | Gray code statements | (a) obtained from binary code |

### 29. 2022-exam · 2022-02-23 · exam ("Part 1", Version A) · pp204–211

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| I.1 | 4 | 7 | model | Capacitated distribution-centre location MILP + minimum throughput N | hw: Σx ≤ M y; b) Σx ≥ N y |
| II.1 | 2 | 8 | logic | Linearise the product of n binaries | (b) z ≤ x_j, z ≥ Σx_j − (n−1) |
| II.2 | 2 | 8 | logic | Product xy of binaries via CNF | (b) with hw derivation |
| II.3 | 1 | 8 | logic | L1-norm problem statements | (a),(b) |
| II.4 | 1 | 11 | cut | B&B + cutting planes combined is called… | (d) other: branch-and-cut |
| II.5 | 1 | 9 | dp | DP for knapsack statements | (b) stage states defined by number of objects |
| III.1 | 1 | 13 | maxflow | Ford–Fulkerson statements | (b) max flow = capacity of min cut |
| III.2 | 1 | 14,5 | transp | Dantzig (multipliers) method for transportation | (b) uses duality |
| III.3 | 1 | 13 | sp | Dijkstra statements | (d) temporary/permanent labels (justified) |
| IV.1 | 1.5 | 15,4 | molp | Bi-objective primal simplex: entering-variable rule | (c) max ratio w.r.t. objective 2 |
| IV.2 | 1.5 | 15 | achv | What achievement functions use | (c),(d) projection from a reference point |
| V.1 | 1.5 | 16 | meta | Genetic algorithm statements | (a),(d) evolutionary; crossover + mutation |
| V.2 | 1.5 | 16 | meta | Gray code statements | (d) from binary code |

### 30. 2022-m1 · 2022-10-17 · MAP 1 · pp212–217

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1a | 1.5 | 7 | model | Sudoku: decision variables | (d) none: x_ijk binary |
| 1b | 1.5 | 7 | model | Sudoku: assignment constraints | (b),(d) |
| 1c | 1.5 | 7 | model | Sudoku: 'any objective works' true/false | (a) true, feasibility problem |
| 2 | 1.5 | 8 | intvar | Integer 0≤x≤u by binary expansion | (c) |
| 3 | 2 | 8 | logic | Knapsack: 'at most k items' | (d) Σx ≤ k |
| 4 | 2 | 7,8 | logic | Makespan objective linearisation | (d) Z ≥ C_j |
| 5 | 2 | 8 | logic | CNF transformation rules | (a),(c) |
| II.1 | 1.5 | 3,6 | lptheory | When primal vs dual simplex is used | (a),(d) |
| II.2 | 2.5 | 9 | dp | Knapsack DP graph: label of a state | (d) [3³,10] |
| II.3a | 1.5 | 2 | lpgraph | ILP from figure: LP relaxation solution | (c) (0, 3/2) |
| II.3b | 2.5 | 10 | bb | Fill in root node P1 of the B&B tree | zLB=−∞, zUB=z=12, x=(0,3/2) |

### 31. 2022-m2 · 2022-10-31 · MAP 2 · pp218–223

*Includes a 'Solving MILP' (cuts) group.*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| I.1a | 1 | 2 | lpgraph | LP relaxation solution from figure | (a) (5/3, 0) |
| I.1b | 2 | 11 | cut | Is −2x1+x2 ≤ 2 valid / a cut? | (b) valid, not a cut |
| I.1c | 1.5 | 11 | cut | Convex hull constraints | (d) x1+x2 ≤ 2, x1 ≤ 1 |
| I.1d | 1.5 | 11 | cut | Chvátal–Gomory with multipliers 1 and 2/3 | (a) 2x2 ≤ 5 ((c) x2 ≤ 2 also accepted) |
| II.1 | 2.5 | 13 | sp | Shortest path: label of node 6 | (a) [4,11] |
| II.2 | 1.5 | 12 | bounds | Circulation with bounds: is the flow feasible? | (b) infeasible: x24=1 below lower bound 2 |
| II.3 | 2.5 | 14 | mst | MST optimal cost | (d) 16 |
| II.4 | 1.5 | 14 | mst | Adapt Kruskal to the maximum spanning tree | hw: take most expensive arcs first, no cycles |
| III.1 | 1.5 | 15 | supp | Which non-dominated vectors are unsupported (figure)? | (d) only z² |
| III.2 | 2.5 | 15,9 | moknap | Bi-objective knapsack DP: labels of a state | (a) [3⁰,(5,9)] and [3³,(10,8)] |
| III.3 | 2 | 15 | supp | ε-constraint statements | (c),(d) finds supported and unsupported in MOILP |

### 32. 2022-m1r · 2022-11-14 · MAP 1 re-do · pp224–229

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1a | 1.5 | 8 | logic | p contiguous ones among n binaries: what auxiliary variables? | (c) n−p+1 binaries y_j |
| 1b | 1.5 | 8 | logic | Big-M constraints for the first sequence | (a) |
| 1c | 1.5 | 7 | model | 'Any objective works' true/false | (a) true, feasibility |
| 2 | 2 | 8 | logic | Linearise xyz | (a) ((b) also accepted) |
| 3 | 1.5 | 1 | other | Components of a decision-making process | (b) context, problem description, formal model, recommendations |
| 4 | 2 | 8 | logic | 'Item k if items i and j' constraint | (b) x_i + x_j ≤ x_k + 1 |
| 5 | 2 | 7 | model | TSP / subtour statements | (a),(d) |
| II.1 | 1.5 | 5 | lptheory | Complementary slackness is used to… | (a) check that feasible x, y are optimal |
| II.2 | 2.5 | 9 | dp | Knapsack DP: label of a state | (b) [3¹,13] |
| II.3a | 2 | 10 | bb | B&B: subproblem x2 ≤ 1 from given P1 | (b) integer optimum |
| II.3b | 2 | 10 | bb | B&B: subproblem x2 ≥ 2 | (a) infeasible |

### 33. 2022-m2r · 2022-11-14 · MAP 2 re-do · pp230–235

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| I.1a | 1 | 2 | lpgraph | LP relaxation solution from figure | (d) (0, 11/3) |
| I.1b | 2 | 11 | cut | Is −3x1+x2 ≤ 3 valid / a cut? | (a) valid and a cut |
| I.1c | 2 | 11 | cut | Convex hull constraints | (b) add x2 ≤ 3 |
| II.1 | 2.5 | 13 | sp | Shortest path: label of node 6 | (b) [4,8] |
| II.2 | 2.5 | 13 | maxflow | Value of the minimum cut | (a) 4 |
| II.3 | 2 | 12 | bounds | Feasible flow with bounds and supplies | hw: x13=2, x35=2, x12=1, x24=2, x25=0, x45=0 |
| III.1 | 2 | 15 | supp | Unsupported vectors + ε-constraint statements | (a),(c) |
| III.2 | 2.5 | 15,9 | moknap | Bi-objective knapsack DP: labels of a state | (a) [3³,(10,8)] (corrected 2026-12-06 from a zoomed scan) |
| IV.1 | 2 | 16 | neigh | Knapsack swap neighbourhood: list neighbours | hw list |
| IV.2 | 1.5 | 16 | meta | Swapping parts of two parents is called… | (d) crossover |

### 34. 2023-m1 · 2023-10-11 · MAP 1 · pp236–240

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1a | 1.5 | 7 | model | Cutting stock: decision variables | (b) x_j integer |
| 1b | 1.5 | 7 | model | Cutting stock: demand constraints | (b) Σ_j c_ij x_j ≥ b_i |
| 1c | 1.5 | 7 | model | 'Any objective works' true/false | (b) false: min Σ x_j |
| 2 | 1.5 | 8 | logic | Linearise the product of n binaries | (d) none: z ≤ x_j, z ≥ Σx_j − (n−1) |
| 3 | 2 | 8 | logic | Write: z = 0 if x = y = 0 | z ≤ x + y |
| 4 | 2 | 7,9 | model | Knapsack model | (c) |
| 5 | 2 | 7 | model | Just-in-time scheduling: tardiness/earliness | (b) C_j − T_j + E_j = d_j |
| II.1 | 2 | 5 | lptheory | Weak/strong duality statements | (a),(c) |
| II.2 | 2 | 9 | dp | Knapsack DP: label of a state | (a) [3⁴,9] |
| II.3a | 2 | 11 | cut | Is −3x1+x2 ≤ 3 valid / a cut? | (a) valid and a cut |
| II.3b | 2 | 11 | cut | Convex hull constraints | (b) |

### 35. 2023-m1r · 2023-11-06 · MAP 1 re-do · pp241–245

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1a | 1.5 | 7 | model | Multiple knapsack with copies: variables | (b) integer 0 ≤ x_ij ≤ u_i |
| 1b | 1.5 | 7 | model | Knapsack capacity constraints | (a) Σ_i w_i x_ij ≤ B_j |
| 1c | 1.5 | 7 | model | Why Σ_j x_ij ≤ u_i is needed | hw explanation |
| 2 | 2 | 8 | logic | Write: z = 1 if x = y = 1 | x + y ≤ z + 1 |
| 3 | 1.5 | 8 | intvar | x ∈ {2,3,4,7} with binaries | (a) |
| 4 | 2 | 8 | logic | 'At most k items' | (d) Σx ≤ k |
| 5 | 2 | 7,8 | logic | Sequencing with setups: big-M precedence | (a) |
| II.1 | 2 | 5 | lptheory | Duality statements | (a),(d) |
| II.2 | 2 | 9 | dp | Knapsack DP: label of state t | (b) [4⁵,11] |
| II.3a | 2 | 10 | bb | B&B: x2 ≤ 3 from given P1 | (b) integer optimum |
| II.3b | 2 | 10 | bb | B&B: x2 ≥ 4 | (a) infeasible |

### 36. 2023-m2 · 2023-10-25 · MAP 2 · pp246–250

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| I.1 | 2.5 | 13 | sp | Shortest path: label of node 6 | (b) [5,12] |
| I.2 | 2 | 12 | bounds | Feasible flow with bounds and supplies | hw: x12=2, x24=1, x25=1, x13=0, x35=0, x45=1 |
| I.3 | 2.5 | 13 | maxflow | Value of the minimum cut | (a) 4 |
| I.4 | 1.5 | 12 | nettheory | Definition of a totally unimodular matrix | (d) every square subdeterminant 0, ±1 |
| II.1 | 2 | 15 | supp | Weighted-sum statements | (a),(c) |
| II.2 | 2 | 15 | dom | Dominating cone in decision space (two max objectives) | (c) |
| II.3 | 2 | 15 | dom | Which outcome vectors are dominated (min)? | (b),(c) |
| II.4 | 2 | 15 | supp | Which non-dominated vectors are unsupported? | (b) z², z³, z⁴ |
| III.1 | 2 | 16 | neigh | Knapsack add-or-remove neighbourhood: list neighbours | hw list |
| III.2 | 1.5 | 16 | constr | A constructive heuristic is… | (d) builds a feasible solution from scratch |

### 37. 2023-m2r · 2023-11-06 · MAP 2 re-do · pp251–255

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| I.1 | 2.5 | 13 | sp | Shortest path: label of node 6 | (d) [5,9] |
| I.2 | 2 | 12 | bounds | Feasible flow with bounds and supplies | hw one feasible flow (others exist) |
| I.3 | 2.5 | 14 | assign | 4x4 assignment: optimal value | (c) 30 |
| I.4 | 1.5 | 14,5 | transp | Why one Dantzig multiplier can be fixed | (b) one constraint is a combination of the others |
| II.1 | 2.5 | 15 | dom | Which outcome vectors are dominated (max)? | (a),(c) |
| II.2 | 2 | 15 | dom | Dominating cone (two min objectives) | (b) |
| II.3 | 2.5 | 15 | supp | Unsupported vectors + ε-constraint statements | (b),(c) |
| III.1 | 1.5 | 16 | constr | Nearest-neighbour TSP tour from city 1 | (c) (1,5,4,3,2) |
| III.2 | 1.5 | 16 | neigh | Knapsack add-one neighbourhood: list neighbours | hw list |
| III.3 | 1.5 | 16 | meta | Diversification vs intensification | (a),(d) |

### 38. 2024-m1 · 2024-10-04 · MAP 1 · pp256–260

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1a | 1.5 | 7 | model | Capacitated facility location: meaning of variables | (a) |
| 1b | 1.5 | 7 | model | Capacity constraint | (d) Σ_j x_ij ≤ u_i y_i |
| 1c | 1.5 | 7 | model | Write the objective | Σ c_ij x_ij + Σ k_i y_i |
| 2 | 1.5 | 8 | intvar | x ∈ [0,2] ∪ [4,7.5] with binaries | (a),(b) |
| 3 | 2 | 8 | logic | Exactly k of n binaries equal 1 | Σx_i = k |
| 4 | 2 | 7 | model | Lot-sizing inventory balance | (d) s_{t−1} + x_t = d_t + s_t |
| 5 | 2 | 8 | logic | Purpose of the satisfiability problem | (b) |
| II.1 | 2 | 6 | lptheory | When a dual-simplex iteration is performed | (c) optimal but infeasible |
| II.2 | 2 | 9 | dp | Knapsack DP: optimal path | (a) s→1⁴→2⁴→3⁴→4⁴→t |
| II.3a | 2 | 10 | bb | B&B: x1 ≤ 2 from given P1 | (c) fractional optimum |
| II.3b | 2 | 10 | bb | B&B: x1 ≥ 3 | (b) integer optimum |

### 39. 2024-m1r · 2024-11-06 · MAP 1 re-do · pp261–265

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1a | 1.5 | 7 | model | Generalised assignment (objects to bins): variables | (b) x_ij binary |
| 1b | 1.5 | 7 | model | Bin capacity constraint | (c) Σ_i w_ij x_ij ≤ u_j |
| 1c | 1.5 | 7 | model | Write the objective | Σ Σ p_ij x_ij |
| 2 | 1.5 | 8 | intvar | x = y1+2y2+…+5y5 with Σy = 1 is… | (d) none: integer 1..5 |
| 3 | 2 | 8 | logic | Write: z = 0 if x = 0 or y = 0 (z ≤ n) | z ≤ nx, z ≤ ny |
| 4 | 2 | 7,8 | logic | Sequencing with setups: big-M constraints | (a),(d) |
| 5 | 2 | 7 | model | TSP statements | (d) subtour definition |
| II.1 | 2 | 4,5 | lptheory | Reading the dual from an optimal primal tableau | (b) dual values in the c̄_j row |
| II.2 | 2 | 9 | dp | Knapsack DP: optimal path | (b) s→1⁰→2²→3⁴→4⁴→t |
| II.3a | 2 | 10 | bb | B&B: x2 ≤ 0 from given P1 | (d) branching makes no sense |
| II.3b | 2 | 10 | bb | B&B: x2 ≥ 2 | (a) infeasible |

### 40. 2024-m2 · 2024-10-22 · MAP 2 · pp266–271

*Includes a 'Solving MILP' group; no heuristics.*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| I.1a | 1 | 2 | lpgraph | LP relaxation solution from figure | (a) (3/5, 8/5) |
| I.1b | 1.5 | 11 | cut | Give a valid inequality and justify | hw: Chvátal–Gomory sum of both constraints |
| I.1c | 2 | 11 | cut | Convex hull constraints | (d) x1+2x2 ≤ 3, x2 ≤ 1 |
| II.1 | 2.5 | 13 | sp | Shortest path: label of node 6 | (b) [4,9] ((d) [5,9] marked as alternative) |
| II.2 | 2.5 | 14 | assign | 4x4 assignment: optimal value | (c) 23 |
| II.3 | 2 | 12 | bounds | Feasible flow with bounds and supplies | hw flow |
| II.4 | 1.5 | 13 | sp | Negative-cost cycle in shortest path | (a),(c) Bellman–Ford detects; may be unbounded |
| III.1 | 2 | 15 | dom | Dominance between two 3-objective vectors (senses not given) | (c) cannot be established |
| III.2 | 1.5 | 15,12 | monet | Bi-objective network flow: which arc enters? | (d) none: use ratio \|c̄²/c̄¹\| |
| III.3 | 2 | 15 | supp | Which non-dominated vectors are unsupported? | (a) only z⁴ |
| III.4 | 1.5 | 15,13 | mosp | MO shortest path label setting: when is a label permanent? | (a) lexicographic minimum |

### 41. 2024-m2r · 2024-11-06 · MAP 2 re-do · pp272–276

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| I.1a | 1 | 2 | lpgraph | LP relaxation solution from figure | (a) (3/5, 8/5) |
| I.1b | 1.5 | 11 | cut | Present a cut and justify | x1 ≤ ½ (hw) |
| I.1c | 2 | 11 | cut | Chvátal–Gomory method is used for… | (b) generating valid inequalities |
| II.1 | 2.5 | 13 | sp | Shortest path: label of node 6 | (a) [4,8] |
| II.2 | 1.5 | 14 | assign | Hungarian: effect of subtracting column minima | (a) optimal assignment unchanged |
| II.3 | 2.5 | 13 | maxflow | Arcs in the minimum cut | (2,4),(3,4),(3,5) |
| II.4 | 2 | 12 | bounds | Network with bounds and supplies: statements | (a) flow on (1,3) ≥ 2 |
| III.1 | 2 | 15 | supp | Weighted-sum statements | (a),(c) |
| III.2 | 2 | 15 | dom | Dominating cone, objectives' senses unspecified | (d) not enough information |
| III.3 | 1.5 | 16 | neigh | Knapsack swap neighbourhood: list neighbours | hw list |
| III.4 | 1.5 | 16 | meta | Metaheuristics vs exact methods | (c) feasible solutions for large problems |

### 42. 2025-m1 · 2025-10-03 · MAP 1 · pp277–282

*Boxes not ticked; letters written in the cover table.*

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1a | 1.5 | 7 | model | Lot-sizing with setups: meaning of x, s, y | D |
| 1b | 1.5 | 7 | model | Demand constraint in period 2 | B (s1 + x2 = d2 + s2) |
| 1c | 1.5 | 8 | logic | Big-M link between x_t and y_t; value of M | x_t ≤ M y_t, M = C |
| 2 | 1.5 | 8 | intvar | Integer 0≤x≤u with binaries | A, C |
| 3 | 2 | 8 | logic | Write: if y1 = 1 then y2 or y3 = 1 | y1 ≤ y2 + y3 |
| 4 | 2 | 5 | lptheory | Primal-dual statements (max primal) | A, C |
| 5 | 2 | 9 | dp | Knapsack DP: optimal path | C |
| 6a | 1.5 | 2 | lpgraph | LP relaxation solution from figure | A (3/5, 8/5) |
| 6b | 2.5 | 11 | cut | Present a cut for the LP solution, justify | x2 ≤ 1 |
| 7a | 2 | 10 | bb | B&B tree (min): subproblem x1 ≤ 0 from P3 | A (impossible) |
| 7b | 2 | 10 | bb | B&B tree: subproblem x2 ≤ 1 from P4 | D (no need to solve) |

### 43. 2025-m2 · 2025-10-20 · MAP 2 (Version A) · pp283–288

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1 | 2.5 | 13 | sp | Shortest path 1→6: label of node 6 | D |
| 2 | 2 | 13 | maxflow | Max flow 1→5: arcs and value of the minimum cut | handwritten p284: cut (1,3), (2,4) [+ (3,2), wrong], value 20 |
| 3 | 2 | 12 | bounds | Given a flow with bounds, choose supplies b that make it feasible | handwritten answer on p285 |
| 4 | 2 | 14 | mst | MST optimal cost | B |
| 5 | 2 | 15 | dom | Which outcome vectors are dominated (max)? | A |
| 6a | 2 | 15 | supp | Which vectors can weighted sums find? | C |
| 6b | 2 | 15 | supp | ε-constraint statements on a figure | A, C |
| 7 | 1.5 | 15,9 | moknap | Bi-objective knapsack DP: labels of a state | C |
| 8 | 2 | 16 | constr | Nearest-neighbour TSP tour from location 2 | A |
| 9 | 2 | 16 | neigh | Knapsack add-one neighbourhood: neighbours, local optimum? | handwritten p288 (capacity 12) |

### 44. 2025-m1r · 2025-11-05 · MAP 1 re-do (Version A) · pp289–294

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1a | 1.5 | 7 | model | Wi-Fi hotspot set covering: decision variables | A |
| 1b | 1.5 | 7 | model | Covering constraints | A |
| 1c | 2 | 8 | logic | Write: if site j open, at least one neighbour open | hw: y_j ≤ Σ_{k∈N(j)} y_k |
| 2 | 1.5 | 8 | logic | Linearise xyz | D |
| 3 | 1.5 | 8 | logic | Suggest M in x ≥ y + c − M(1−z) | hw: M = b + c |
| 4 | 2 | 3 | lptheory | LP in standard max form: can simplex start directly? | B |
| 5 | 2 | 9 | dp | Knapsack DP: optimal path | C |
| 6a | 1.5 | 2 | lpgraph | LP relaxation solution from figure (or unbounded?) | D (unbounded) |
| 6b | 2.5 | 11 | cut | Present a valid inequality, justify | handwritten answer on p292 (first line should read ≤ −6, see gaps.md) |
| 7a | 2 | 10 | bb | B&B tree state: subproblem x1 ≤ 1 from P4 | C |
| 7b | 2 | 10 | bb | B&B tree state: subproblem x1 ≥ 2 from P4 | A |

### 45. 2025-m2r · 2025-11-05 · MAP 2 re-do (Version A) · pp295–300

| Q | Pts | Ch | Type | Question | Official answer |
|---|---|---|---|---|---|
| 1 | 2 | 13 | maxflow | Max flow 1→5: value | D |
| 2 | 2 | 13 | sp | Shortest path: for which c does removing arc (3,4) change nothing? | handwritten p296 |
| 3 | 2 | 12 | bounds | Feasible flow with bounds and given supplies | handwritten answer on p297 |
| 4 | 2.5 | 14 | assign | Assignment: optimal value | B |
| 5 | 2 | 15 | dom | Which outcome vectors are dominated (min)? | A, C |
| 6a | 2 | 15 | supp | Which vectors can the ε-constraint method find? | D |
| 6b | 2 | 15 | achv | Achievement function with given λ, ρ, z⁰: which vector is optimal? | C |
| 7 | 1.5 | 15,9 | moknap | Bi-objective knapsack DP: labels of a state | A, B |
| 8 | 2 | 16 | meta | Constructive / improvement / metaheuristic statements | A |
| 9 | 2 | 16 | neigh | Knapsack swap neighbourhood: list neighbours | handwritten p300 (capacity 9) |

## 3. Summary

### 3.1 Chapters: how often they are examined

A question counts for every chapter it is tagged with. 'Papers' = papers with at least one such question. 2012–2015 = 13 papers, 2016–2026 = 32 papers (of which 16 are the 2022–2025 MAPs, shown separately because they are the best guide to the 2027 re-dos).

| Ch | Title | 2012–15 questions | 2012–15 papers | 2016–26 questions | 2016–26 papers | MAPs 2022–25 questions | MAPs 2022–25 points |
|---|---|---|---|---|---|---|---|
| 1 | How OR works | 0 | 0 | 1 | 1 | 1 | 1.5 |
| 2 | LP models, graphical | 8 | 7 | 14 | 14 | 7 | 8.5 |
| 3 | Simplex (why) | 0 | 0 | 2 | 2 | 2 | 3.5 |
| 4 | Simplex tableau | 2 | 2 | 2 | 2 | 1 | 2 |
| 5 | Duality | 1 | 1 | 10 | 10 | 6 | 11 |
| 6 | Dual simplex, re-optimising | 6 | 6 | 9 | 9 | 2 | 3.5 |
| 7 | Building MILP models | 10 | 10 | 38 | 18 | 28 | 46 |
| 8 | Modelling tricks | 15 | 10 | 45 | 19 | 26 | 46.5 |
| 9 | Knapsack and DP | 2 | 2 | 15 | 14 | 13 | 27 |
| 10 | Branch-and-bound | 7 | 7 | 20 | 14 | 13 | 26.5 |
| 11 | Cuts and preprocessing | 11 | 7 | 22 | 16 | 13 | 25 |
| 12 | Network flows, network simplex | 10 | 10 | 14 | 12 | 10 | 18.5 |
| 13 | Shortest paths, max flow | 6 | 4 | 24 | 14 | 15 | 34 |
| 14 | Transportation, assignment, MST | 6 | 5 | 18 | 14 | 8 | 16.5 |
| 15 | Multi-objective | 15 | 7 | 43 | 17 | 26 | 51.5 |
| 16 | Heuristics | 6 | 6 | 23 | 14 | 13 | 22.5 |

### 3.2 Recurring question types

Counts are questions (sub-questions) of each type. 'Last seen' lists the three most recent papers.

| Code | Type | 2012–15 questions | 2016–26 questions | MAPs 2022–25: questions / papers (of 16) / points | Last seen |
|---|---|---|---|---|---|
| model | Build or pick a MILP model for a story problem (variables, constraints, objective) | 10 | 34 | 25 / 8 / 40 | 2025-m1r, 2025-m1, 2024-m1r |
| logic | Logic, big-M and linearisation tricks (products of binaries, \|x\|, min/max, implications, 'at most k', CNF/SAT) | 9 | 37 | 21 / 8 / 39 | 2025-m1r, 2025-m1, 2024-m1r |
| intvar | Integer or disjoint-domain variable written with binaries | 2 | 6 | 5 / 5 / 7.5 | 2025-m1, 2024-m1r, 2024-m1 |
| lpgraph | Read the LP-relaxation optimum off a figure | 0 | 7 | 7 / 7 / 8.5 | 2025-m1r, 2025-m1, 2024-m2r |
| lptheory | Simplex / duality / dual-simplex statements | 0 | 9 | 8 / 8 / 15 | 2025-m1r, 2025-m1, 2024-m1r |
| dp | Knapsack DP graph: label of a state, optimal path, or full solve | 2 | 9 | 8 / 8 / 17 | 2025-m1r, 2025-m1, 2024-m1r |
| bb | Branch-and-bound: full graphical tree (old) or 'what happens to subproblem X' (MAPs) | 7 | 20 | 13 / 7 / 26.5 | 2025-m1r, 2025-m1, 2024-m1r |
| gomory | Gomory fractional cut from an optimal tableau + dual-simplex re-optimisation | 6 | 6 | 0 / 0 / 0 | 2020-r1, 2019-p1, 2017-p1 |
| cut | Valid inequality / cut / convex hull / Chvátal–Gomory (short form) | 1 | 16 | 13 / 7 / 25 | 2025-m1r, 2025-m1, 2024-m2r |
| prep | Preprocessing: implications of fixing binaries | 4 | 0 | 0 / 0 / 0 | 2015-r1, 2014-p1, 2013-p1 |
| other | Other (components of a decision process) | 0 | 1 | 1 / 1 / 1.5 | 2022-m1r |
| mcnf | Min-cost flow optimality check: network simplex (π, reduced costs) or negative cycle | 9 | 1 | 0 / 0 / 0 | 2016-r2, 2015-p2, 2015-r2 |
| nettheory | Network-flow theory statements (total unimodularity) | 0 | 1 | 1 / 1 / 1.5 | 2023-m2 |
| bounds | Feasible flow with lower/upper bounds and supplies | 0 | 8 | 8 / 8 / 15.5 | 2025-m2r, 2025-m2, 2024-m2r |
| sp | Shortest-path labels (Dijkstra / Bellman–Ford) | 0 | 14 | 9 / 8 / 21 | 2025-m2r, 2025-m2, 2024-m2r |
| maxflow | Max flow / min cut (Ford–Fulkerson) | 2 | 8 | 5 / 5 / 11.5 | 2025-m2r, 2025-m2, 2024-m2r |
| assign | Assignment problem (Hungarian, optimal value) | 4 | 8 | 4 / 4 / 9 | 2025-m2r, 2024-m2r, 2024-m2 |
| transp | Transportation problem (NW corner, Dantzig u-v, its dual) | 1 | 6 | 1 / 1 / 1.5 | 2023-m2r, 2022-exam, 2019-p2 |
| mst | Minimum spanning tree (Kruskal) | 1 | 4 | 3 / 2 / 6 | 2025-m2, 2022-m2, 2021-exam |
| dom | Dominance: dominated vectors, dominating cones | 0 | 8 | 8 / 6 / 16.5 | 2025-m2r, 2025-m2, 2024-m2r |
| supp | Supported vs unsupported vectors; weighted-sum and ε-constraint statements | 2 | 12 | 11 / 8 / 22 | 2025-m2r, 2025-m2, 2024-m2r |
| achv | Achievement (Tchebycheff) function | 5 | 6 | 1 / 1 / 2 | 2025-m2r, 2022-exam, 2020-r2 |
| molp | Bi-objective LP/ILP efficient set (graphical or bi-objective simplex) | 3 | 5 | 0 / 0 / 0 | 2022-exam, 2020-r2, 2018-r2 |
| mosp | Multi-objective shortest-path labels | 4 | 2 | 1 / 1 / 1.5 | 2024-m2, 2017-r2, 2015-r2 |
| moknap | Bi-objective knapsack DP labels | 0 | 5 | 4 / 4 / 8 | 2025-m2r, 2025-m2, 2022-m2r |
| monet | Bi-objective network simplex (entering arc by ratio) | 1 | 4 | 1 / 1 / 1.5 | 2024-m2, 2021-exam, 2019-p2 |
| constr | Constructive heuristics (nearest-neighbour TSP, definitions) | 0 | 3 | 3 / 3 / 5 | 2025-m2, 2023-m2r, 2023-m2 |
| neigh | Knapsack neighbourhood: list neighbours, local optimum? | 0 | 6 | 6 / 6 / 11 | 2025-m2r, 2025-m2, 2024-m2r |
| meta | Metaheuristic concepts (SA, TS, GA, Gray code, intensification/diversification) | 6 | 14 | 4 / 4 / 6.5 | 2025-m2r, 2024-m2r, 2023-m2r |

### 3.2a Codes → patterns in `wiki/exam-patterns.md` (2026-12-06)

P1 model, other · P2 logic (rules between binaries) · P3 logic (big-M switches, min-max: 2022-m1 Q4, 2022-m1r 1a–b, 2023-m1r Q5, 2024-m1r Q4, 2025-m1 1c, 2025-m1r Q3) · P4 intvar · P5 lptheory · P6 dp · P7 lpgraph · P8 bb · P9 cut · P10 sp · P11 maxflow · P12 bounds, nettheory · P13 assign, transp, mst · P14 dom · P15 supp, achv (MCQ) · P16 moknap, monet, mosp (MCQ) · P17 neigh · P18 constr, meta. Retired: R1 gomory · R2 prep · R3 mcnf and full transportation/Hungarian runs · R4 molp and full monet/mosp runs · R5 essays (achv, supp, meta) and CPLEX questions.

Correction: 2025-m2 Q2 (p284) and 2025-m2r Q9 (p300) have handwritten official answers; p288 and p296 probably do too. Look at the page images.

### 3.3 What the MAPs ask (2022–2025, 16 papers incl. re-dos)

Types grouped by the 2026/27 split (MAP 1 = modelling + solving MILP, MAP 2 = networks + multi-objective + heuristics), counted over all 16 MAP papers (the cut questions in the 2022 and 2024 MAP 2s count under MAP 1 topics). Ranked by number of papers, then points.

**MAP 1 topics** (modelling, LP/simplex, B&B, cuts, knapsack DP): model 8 papers / 40 pts; logic 8 papers / 39 pts; dp 8 papers / 17 pts; lptheory 8 papers / 15 pts; bb 7 papers / 26.5 pts; cut 7 papers / 25 pts; lpgraph 7 papers / 8.5 pts; intvar 5 papers / 7.5 pts; other 1 paper / 1.5 pts.

**MAP 2 topics** (networks, multi-objective, heuristics): supp 8 papers / 22 pts; sp 8 papers / 21 pts; bounds 8 papers / 15.5 pts; dom 6 papers / 16.5 pts; neigh 6 papers / 11 pts; maxflow 5 papers / 11.5 pts; assign 4 papers / 9 pts; moknap 4 papers / 8 pts; meta 4 papers / 6.5 pts; constr 3 papers / 5 pts; mst 2 papers / 6 pts; achv 1 paper / 2 pts; transp 1 paper / 1.5 pts; nettheory 1 paper / 1.5 pts; mosp 1 paper / 1.5 pts; monet 1 paper / 1.5 pts.

**Three most frequent per MAP (for the patterns page):**

- MAP 1: (1) a modelling story split into 2–3 sub-questions (pick the variables, pick a constraint, write the objective or judge "any objective works"), in all 8 MAP 1s, about 4.5 pts each; (2) logic / big-M / linearisation items (products of binaries, "at most k", "if … then", disjoint domains), all 8; (3) branch-and-bound on a drawn ILP ("subproblem x ≤ k from P1 is infeasible / integer / fractional / not needed"), 7 of 8. Close behind, each in all 8 MAP 1s but worth less: the knapsack DP graph (label of a state or the optimal path, 2–2.5 pts) and one LP-theory MCQ (duality, dual simplex, reading the dual from a tableau).
- MAP 2: (1) multi-objective statements on a figure (which vectors are supported or unsupported, what weighted sums and the ε-constraint method can find), all 8 MAP 2s; (2) a shortest-path question, all 8 (the label of the last node, 2.5 pts, in 7 of them); (3) feasible flow with lower/upper bounds and supplies (write or check a flow), all 8. Next: dominated vectors / dominating cone (6 of 8) and listing knapsack neighbours (6 of 8).

### 3.4 Trends worth knowing

- **Each MAP is the same script with new numbers.** Every MAP 1 since 2022: modelling story → logic items → LP theory MCQ → knapsack DP graph → one drawn ILP (LP-relaxation point, then B&B subproblems or a cut). Every MAP 2 contains a shortest-path question, a bounded-flow question, one of max flow / assignment / MST, a multi-objective group and (6 of 8) a heuristics group.
- **Instances are reused.** The ILP max x1+8x2 (2x1+x2≤4, x1+2x2≤3) appears in 2022 MAP 1 and its re-do. The ILP max x1+4x2 (2x1+3x2≤11, x1+x2≤5) appears in the 2022 MAP 2 re-do, 2023 MAP 1 and the 2023 MAP 1 re-do. The ILP max 2x1+5x2 (2x1+3x2≤6, x1−x2≥−1) appears in the 2024 MAP 1 re-do, 2024 MAP 2 and 2025 MAP 1, with sign-flipped variants in the 2024 MAP 2 re-do and the 2025 MAP 1 re-do. The 6-item knapsack (values 4,5,10,2,6,3; weights 4,4,3,6,2,1) is in both 2025 MAP 2s. The DP graph layout (nodes s, 1⁰…4⁵, t) is the same every year.
- **Gone since the MAP format (keep the teaching short):** the full Gomory-cut-from-tableau + dual simplex question (12 times in 2012–2020, never in a MAP), preprocessing implications (last 2015), the min-cost-flow network-simplex optimality check (9 times in 2012–2015, last 2016), essays on achievement functions (11 times, only one MCQ variant since, 2025 MAP 2 re-do), bi-objective LP/ILP efficient-set questions (graphical ones last in 2020, a simplex-rule MCQ in Feb 2022), long SA/TS/GA essays (now 1–2 MCQs).
- **New with the MAP format:** reading the LP optimum off a figure, short valid-inequality / convex-hull items, bounded-flow feasibility, supported vs unsupported vectors, dominating cones, bi-objective knapsack DP labels, nearest-neighbour TSP and neighbourhood listing.
- **Answer conventions:** wrong ticks cost points within a group, a group can't go below 0 [EXAMS p213], [EXAMS p284]. Several MCQs have more than one correct letter, and the lecturer twice accepted an extra letter (2022 MAP 2 I.1d, 2022 MAP 1 re-do 2).

## 4. What I couldn't read or settle

- **No official answers:** the two 2015 re-dos (typed, blank answer spaces). The three typed 2025 papers do have keys: letters handwritten in each cover's answer table (p283, p289, p295) and short written answers on p290–291 (found 2026-12-05; vector handwriting the text layer misses). The MAP 2s also have handwritten answers to open questions 2 and 9 (p284, p288, p296, p300).
- **Pointer-only "answers"** ("see lectures", "see past exams", "same as the partial"): 2013-p2 3.2; 2014-r2 3.2; 2014-p2 1.1, 3.1, 3.2, 4.1; 2015-p2 3.2; 2016-r2 3.2; 2017-r2 4.1; 2018-r2 4; 2019-p2 1.1, 3.2, 4; all of 2020-r1; 2020-r2 1.1, 3.2, 4; 2021 exam I.1 in versions A/B (answered in C).
- **Handwritten neighbour lists** (all checked 2026-12-06 and correct: 2022 MAP 2 re-do IV.1, capacity 9; 2023 MAP 2 III.1, capacity 15; 2023 MAP 2 re-do III.2, capacity 11; 2024 MAP 2 re-do III.3, capacity 10) are not transcribed: the scan is small and some listed vectors look inconsistent with the capacity. Re-derive them when writing those pages.
- **Handwritten B&B trees and tableaus (2014–2020):** only the LP and integer optima are recorded here. The node-by-node values need a zoomed render, and should be recomputed by script anyway (CLAUDE.md §1.4).
- **Point inconsistencies:** 2014-r1 prints 3.1 as [4] under a 7-point section, so the paper sums to 17 (a 3-point part may be missing from the scan). 2017-p2, 2019-p2 and 2020-r2 have no question 2.1 (section II starts at 2.2; the 2017 header is corrected by hand to 4.5 pts).
- **Ambiguous ticks:** 2024 MAP 2 II.1 has (b) ticked and (d) marked "OR": not a real ambiguity, node 6 ties at cost 9, so both labels are correct (checked 2026-12-06). 2021 Version A II.1 has a faint mark in (a) as well as the tick in (d). Versions A and B of the 2021 exam were not transcribed separately. The versions also reword or negate options (2021 II.1–II.4, III.1, III.2, V.1), so their keys differ; both keys are on `wiki/practice/exams/final-2021-11-25.md`. Versions A and B tick "Bellman–Ford checks for dual feasibility" in III.1. Version A's group V header says 2 points, but its questions add up to 3. Version C's II.1(b) subscripts are corrected by hand. 2022 exam: p210 is blank too, and p206 already prints the rule that a group's score can't go below 0. EXAMS p211 (end of the 2022 exam) is blank.
- Every paper had a readable date.
- 2024 MAP 2 I.1a: the figure legend was corrected by hand from 3x1+2x2=0 to 2x1+5x2=0 [EXAMS p267].

