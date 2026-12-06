---
title: "Gaps and errors in the course material"
type: hub
tags: [meta]
updated: 2026-12-05
---

Things missing from `raw/`, contradictions between sources, and slips in the official material. Each item says what the wiki does about it.

## Missing or unclear

- **A 2025 MAP question that's unbounded as printed.** The MAP 1 re-do's question 6 [EXAMS p292] is the 3 Oct 2025 MAP 1 question 6 [EXAMS p277–282] with both inequality signs reversed. As printed, the LP relaxation is unbounded, the re-do added "the problem is unbounded" as option (d), and the official key gives (d) [EXAMS p289]. Handled in [[l02-lp-models-and-graphical-method]].
- **The 2025 answer keys are handwriting on the covers.** The three typed 2025 papers have the official letters handwritten in the answer table on each cover [EXAMS p283, p289, p295], and the MAP 1 re-do has written answers for its short questions [EXAMS p290–291]. Text extraction misses them, so read the page images. The two MAP 2s also have handwritten answers to their open questions 2 and 9 [EXAMS p284, p288, p296, p300].
- **Re-do details.** The plan only says "MAPs Re-Dos: 27/01/2027 (time TBA)" [PLAN p3]. Whether both MAPs can be re-done that day, and whether a re-do replaces the original grade, isn't stated. *Ask the lecturers.*
- **No papers for 2018/19 or 2020/21** in the compilation.

## Contradictions

- **2021 exam, question II.4: the versions' keys disagree.** Version A ticks "a cut can always be obtained with Gomory's method" [EXAMS p189], but Version B leaves "a cut can be obtained with Gomory's method for some problems" unticked [EXAMS p195]. Handled on [[final-2021-11-25]].
- **Project page limit.** The upload rules say the report has "at most 20" pages [PROJ p1], but the contents section says "at most 15" [PROJ p2]. Plan for 15 to be safe.

## Slips in the slides and solutions

- **Slips in the heuristics material** (handled in [[l16-heuristics-and-metaheuristics]]):
  - 2013 simulated-annealing answer: it applies the minimisation acceptance formula to a maximisation knapsack and computes a probability ($e^{-1} = 0.368$) for a move from 100 to 120, which is an improvement and is accepted outright. The conclusion (accept) is right; the calculation shouldn't be there [EXAMS p46].
  - The size of the three-position swap neighbourhood $V^3$ is printed as $(n-2)(n-1)n/6 + 1$; since each triple can be rearranged in two ways, it looks like it should be $2 \cdot n(n-1)(n-2)/6 + 1$ [LS p22]. Never asked.

- **The sign of the achievement function's tie-breaking term** (handled in [[l15-multi-objective-optimisation]]): the slides and the 2025 MAP 2 re-do subtract the $\rho$ term [W1112 p47], [EXAMS p298]; the 2012 answer adds it [EXAMS p14–15], which is the standard form. Subtracting breaks ties the wrong way. Because $\rho$ is tiny, it has never changed a MAP answer.

- **Slips in the transportation, assignment and negative-cycle material** (all handled in [[l14-transportation-assignment-mst]]):
  - The transportation LP writes the $d_2$ and $d_3$ demand constraints as row sums instead of column sums [W910 p50].
  - Hungarian method, step 4.3: it says to add the minimum to "the crossed elements"; it should be only the elements crossed twice [W910 p54].
  - The negative-cycle algorithm writes Δ as a set instead of the minimum residual capacity on the cycle [W910 p55]. Its example gives arc (3, 4) the bound [0, 3], while the same network earlier has [0, 2] [W910 p56], [W910 p19].
  - January 2014 re-do, transportation question: the handwritten costs 222,000 → 218,000 are wrong; comments added to the PDF correct them to 96,000 → 92,000, which a recomputation confirms [EXAMS p55].
  - A network exercise prints one constraint as "$x_{35} + x_{35} + x_{45} \le 2$"; it should start with $x_{34}$ [NFEX p8].

- **Gaps in the shortest-path and max-flow material** (all handled in [[l13-shortest-paths-and-max-flow]]):
  - Ford–Fulkerson's step size Δ is written without a "min" and uses $u - x$ even for backward arcs [W910 p43].
  - The Dijkstra and Bellman–Ford pseudocode has blanks, and negative-cycle detection is left out [W910 p40–41]; the chapter fills them in, labelled as Claude's.
  - The shortest-path LP leaves $x_{12}$ out of its non-negativity line [W910 p38].
  - Minimum cuts and max-flow = min-cut aren't in the slides at all, although the MAPs ask for them; the chapter teaches them from the exercises and past papers.
  - 2025 MAP 2, question 2: the official minimum-cut answer also lists arc (3, 2), which crosses the cut backwards; the cut value 20 is correct [EXAMS p284].

- **Slips in the network-flow slides and answers** (all handled in [[l12-network-flows]]):
  - The max-flow model gives the return arc $(t, s)$ cost +1, but the objective "minimise $-x_{ts}$" means cost −1 [W910 p25].
  - The all-destinations shortest-path model writes the source's supply as $n - 1$, where $n$ is the number of arcs in the course's notation; it should be the number of nodes minus 1 [W910 p27].
  - Assumption 2 swaps the dimensions $m$ and $n$, and Assumption 3 is missing a minus sign [W910 p8]. The network simplex pseudocode's while-condition is blank [W910 p18].
  - 2013 network-simplex answer: it uses cost 7 for arc (2, 3), but the figure shows 9; the conclusion is unchanged [EXAMS p39].
  - January 2014 re-do: the handwritten answer gives arc (3, 5) reduced cost 7; it should be 5; the conclusion is unchanged [EXAMS p52].

- **Slips in official cut and preprocessing answers** (all handled in [[l11-cutting-planes-and-preprocessing]]):
  - 2012 and 2013 first partials: the answer gives $x_4 + x_2 \le 1$, which isn't valid because (0, 1, 0, 1) is feasible; it should be $x_1 + x_2 \le 1$ [EXAMS p7], [EXAMS p38].
  - 2017 Gomory question: in the final tableau, the $x_1$-row entry under $s_4$ should be +1, not −1, and the $s_1$-row entry under $s_2$ should be 0, not 1 [EXAMS p141].
  - A preprocessing answer writes the third inequality as $x_2 + x_3 \le 2$; it should be $\le 1$ [EXAMS p154].
  - 2025 MAP 1 re-do, question 6b: the handwritten answer's first line reads $-2x_1 - 3x_2 \le 6$; it should be $\le -6$ [EXAMS p292].
  - 2014 preprocessing answer: it writes $y_2 = 20$ and $y_3 = 5$ where the constraints only give $y_2 \ge 10$ and $y_3 \ge 10/3$; its conclusions still hold [EXAMS p65].

- **"Dual infeasible" should be "dual feasible".** After a constraint is added to an optimal tableau, the slide calls the tableau "primal optimal (i.e., dual infeasible)" [W78 p24]. Primal optimal means dual *feasible*. Handled in [[l06-dual-simplex-and-reoptimisation]].
- **7/3 should be 7/5.** In the dual-simplex step for subproblem P2, the bottom-row entry under $x_5$ is printed 7/3; the slide's own $z_j$ row gives 7/5 [W78 p27].
- **Arithmetic slips in official Gomory answers.** 2013 first partial: the new value of $x_3$ is printed 1357/276 but is 111/23 = 1332/276 [EXAMS p36]. January 2014 re-do: the cut's $x_1$ coefficient is written −12/5 instead of −2/5, and $x_3$ appears where $x_4$ is meant [EXAMS p51]. 2014 first partial: the $x_1$-row entry under $x_5$ reads 1/2 instead of −1/2 [EXAMS p63]. 2012 first partial: the answer stops at (2/3, 1), but a zero reduced cost means other optima exist, including the integer point (1, 1) [EXAMS p5]. All handled in [[l06-dual-simplex-and-reoptimisation]].
- **The dual simplex ratio formula** in the pseudocode works as written for a minimisation; for a maximisation the official answers effectively use absolute values [LPR p114]. Chapter 6 teaches the absolute-value version.

- **A slip in the handwritten R1(c) solution.** The complementary-slackness step appears to read "since $x_2^* = 0$", but the argument needs $x_2^* \ne 0$ (the solution has $x_2^* = 3/2$) [LPSOL p7–8]. Handled in [[l05-duality]].

- **Minimum k-cluster sum written as a maximisation.** The problem asks for the *minimum* sum of within-cluster distances, but the model slide and the official answer to the 2012 first partial both say "maximize" [W56 p11], [EXAMS p10]. The handwritten model minimises [MILPN p4]. Handled in [[l07-building-milp-models]].
- **A typo in an official spanning-tree model.** One subtour constraint reads $x_{35} + x_{35} + x_{45} \le 2$; it should be $x_{34} + x_{35} + x_{45} \le 2$ [EXAMS p23]. Handled in [[l07-building-milp-models]].
- **A sign slip in the official fewest-unsatisfied-equations model, corrected on the page.** The printed linking constraint is $M y_i \ge e'_i - e''_i$, which lets an equation that misses in the other direction ($e''_i > e'_i$) count as satisfied. A lecturer's note on the page corrects it to $e'_i + e''_i$ [EXAMS p24]. Handled in [[l08-modelling-tricks]].
- **A sign slip in the piecewise-linear model.** The slide writes $\lambda_i \le y_{i-1} - y_i$; it should be $\lambda_i \le y_{i-1} + y_i$. It also calls the $\lambda_i$ "strictly positive" ($\ge 0$ is what's needed) and writes the last breakpoint as $l_r$ where $l_k$ is meant [W34 p74]. Handled in [[l08-modelling-tricks]].
- **A missing $x$ in the min-max model.** The constraint reads $\alpha \ge c_p^\top + d_p$; it should be $\alpha \ge c_p^\top x + d_p$ [W34 p44]. Handled in [[l08-modelling-tricks]].
- **A loose bound in a min-max example.** The slide takes the lower bound $l = -10$ from an infeasible point. The bound is still valid, just not tight [W34 p64]. Handled in [[l08-modelling-tricks]].
- **Loose wording in an official dynamic-programming answer.** The official answer to a February 2022 question says the states of each layer are defined by the number of objects [EXAMS p207]; in the slides each layer is one object and its states are the capacity used [W56 p23]. Handled in [[l09-knapsack-and-dynamic-programming]].
- **Branch-and-bound slips.** The slide prints $x_1 = 1.65$ at nodes 4–5 where $5/3$ is meant [W78 p22]. It words the bound rule as "lower than" while the algorithm uses $\le$ [W78 p17, p29]. Two official trees swap the $z_{LB}$ and $z_{UB}$ labels [EXAMS p4, p20], and one prints 10.26 for $41/4 = 10.25$ [EXAMS p20]. The January 2017 re-do's tree prints the root value 103.5; it is 103 [EXAMS p135]. Handled in [[l10-branch-and-bound]].
- **An unbounded exam question.** The January 2014 re-do's question 1.2 gives no sign restriction for $x_1$, so the problem is unbounded as printed [EXAMS p48]. Handled in [[l08-modelling-tricks]].

- **"37 Euros" should be 370 €.** In the EERT-GIF example the profit coefficients (30 € and 40 €) are divided by 10 before solving [LPR p31], so the optimal value 37 means 370 € per day. The interpretation slide calls it "37 Euros" [LPR p61]. Handled in [[l04-simplex-tableau]].
