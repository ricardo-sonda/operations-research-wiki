---
title: "Exam patterns"
type: hub
tags: [exam]
updated: 2026-12-06
---

Eighteen question types cover every question in the sixteen MAP papers of 2022–2025 (eight MAP 1s and eight MAP 2s, re-dos included). Learn to recognise each one in the first 30 seconds and run its recipe. Five more types filled the older open-question papers but haven't appeared since the MAPs began in 2022; they're listed at the end so you know not to drill them. For when to practise which paper, see [[study-plan|the study plan]]; for the papers themselves, [[practice/index|Practice]].

> [!abstract] What a MAP looks like
> - **Both MAPs:** 30 minutes, 20 points, a stapled booklet of multiple-choice questions plus a few short written answers ("justify", "write the constraint", "list the neighbours") [EXAMS p283–284], [EXAMS p289–290]. Basic scientific calculator only [EXAMS p283].
> - **MAP 1** (2025): *Modelling MILP problems*, 8 points (a story in three parts, then two short modelling items), and *Solving MILP problems*, 12 points (an LP-theory question, a knapsack dynamic-programming graph, one drawn integer program with its LP optimum, a cut and two branch-and-bound subproblems) [EXAMS p278–282], [EXAMS p290–294].
> - **MAP 2** (2025): *Network flows*, 8.5 points (shortest path, max flow, a flow with bounds, a spanning tree or assignment); *Multi-objective optimization*, 7.5 points; *Heuristics*, 4 points [EXAMS p284–288], [EXAMS p296–300].
> - **Scoring:** a wrong answer loses points, but only inside its group, and a group can't score below 0 [EXAMS p284]. Several questions have more than one correct letter [EXAMS p267].

"Papers" counts the 2022–2025 MAPs that contained the pattern. Patterns P7 and P9 also appeared in the 2022 and 2024 MAP 2s, which opened with a small "solving MILP" group; under the 2026/27 plan that material comes before MAP 1 [PLAN p2], so they're filed under MAP 1.

| # | Pattern | MAP | Papers (2022–25) | Typical points | Where it's taught |
|---|---|---|---|---|---|
| P1 | [[exam-patterns#P1 Modelling a story problem\|Modelling a story problem]] | 1 | 8 of 8 | 3–8.5 per paper, 1.5 per part | [[l07-building-milp-models#1. A recipe for any model\|Ch 7 §1–8]] |
| P2 | [[exam-patterns#P2 Rules between binary variables\|Rules between binary variables]] | 1 | 8 of 8 | 1.5–2 per item, 2–4 per paper | [[l08-modelling-tricks#1. Rules between yes/no decisions\|Ch 8 §1–2]] |
| P3 | [[exam-patterns#P3 Big-M switches and min-max\|Big-M switches and min-max]] | 1 | 6 of 8 | 1.5–2 per item | [[l08-modelling-tricks#4. Big-M: switching a constraint on and off\|Ch 8 §4–6]] |
| P4 | [[exam-patterns#P4 Integer values from binaries\|Integer values from binaries]] | 1 | 5 of 8 | 1.5 | [[l08-modelling-tricks#3. Integer and discrete values from binaries\|Ch 8 §3]] |
| P5 | [[exam-patterns#P5 LP theory statements\|LP theory statements]] | 1 | 8 of 8 | 1.5–2 | [[l05-duality#3. Weak and strong duality\|Ch 5 §3–6]], [[l06-dual-simplex-and-reoptimisation#2. Optimal but infeasible\|Ch 6 §2]] |
| P6 | [[exam-patterns#P6 Knapsack DP graph\|Knapsack DP graph]] | 1 | 8 of 8 | 2–2.5 | [[l09-knapsack-and-dynamic-programming#3. Labels: the longest path, one layer at a time\|Ch 9 §3–4]] |
| P7 | [[exam-patterns#P7 LP optimum from a drawing\|LP optimum from a drawing]] | 1 | 3 of 8, plus 4 MAP 2s | 1–1.5 | [[l02-lp-models-and-graphical-method#7. Finding the optimum by sliding the objective line\|Ch 2 §5–8]] |
| P8 | [[exam-patterns#P8 Branch-and-bound subproblems\|Branch-and-bound subproblems]] | 1 | 7 of 8 | 2–2.5 per part, 4 per paper | [[l10-branch-and-bound#7. The MAP question: what happens to this subproblem?\|Ch 10 §3–5, §7]] |
| P9 | [[exam-patterns#P9 Valid inequalities and cuts\|Valid inequalities and cuts]] | 1 | 3 of 8, plus 4 MAP 2s | 1.5–2.5 per item, 2.5–5 per paper | [[l11-cutting-planes-and-preprocessing#1. Valid inequalities, cuts and the convex hull\|Ch 11 §1–2]] |
| P10 | [[exam-patterns#P10 Shortest-path labels\|Shortest-path labels]] | 2 | 8 of 8 | 2–2.5 | [[l13-shortest-paths-and-max-flow#1. Dijkstra: labels that become permanent\|Ch 13 §1–3]] |
| P11 | [[exam-patterns#P11 Maximum flow and minimum cut\|Maximum flow and minimum cut]] | 2 | 5 of 8 | 2–2.5 | [[l13-shortest-paths-and-max-flow#5. The minimum cut: the bottleneck that proves you're done\|Ch 13 §4–5]] |
| P12 | [[exam-patterns#P12 Feasible flow with bounds\|Feasible flow with bounds]] | 2 | 8 of 8 | 1.5–2 | [[l12-network-flows#3. Is this flow feasible?\|Ch 12 §1, §3–4]] |
| P13 | [[exam-patterns#P13 Assignment, transportation and spanning trees\|Assignment, transportation and spanning trees]] | 2 | 6 of 8 | 1.5–2.5 | [[l14-transportation-assignment-mst#3. The assignment problem and the Hungarian algorithm\|Ch 14 §3, §5]] |
| P14 | [[exam-patterns#P14 Dominance and dominating cones\|Dominance and dominating cones]] | 2 | 6 of 8 | 2–2.5 | [[l15-multi-objective-optimisation#2. Dominance: when one outcome is simply better\|Ch 15 §2–3]] |
| P15 | [[exam-patterns#P15 Supported vectors and scalarising methods\|Supported vectors and scalarising methods]] | 2 | 8 of 8 | 2–2.5 per item, 2–4 per paper | [[l15-multi-objective-optimisation#6. Supported and unsupported non-dominated vectors\|Ch 15 §6–9]] |
| P16 | [[exam-patterns#P16 Multi-objective labels and rules\|Multi-objective labels and rules]] | 2 | 5 of 8 | 1.5–2.5 | [[l15-multi-objective-optimisation#10. Bi-objective knapsack: dynamic programming with several labels\|Ch 15 §10]] |
| P17 | [[exam-patterns#P17 Knapsack neighbourhoods\|Knapsack neighbourhoods]] | 2 | 6 of 8 | 1.5–2 | [[l16-heuristics-and-metaheuristics#3. Neighbourhoods: which solutions are next door\|Ch 16 §3–4]] |
| P18 | [[exam-patterns#P18 Heuristic concepts and nearest neighbour\|Heuristic concepts and nearest neighbour]] | 2 | 6 of 8 | 1.5–2 | [[l16-heuristics-and-metaheuristics#2. Building a solution from scratch: constructive heuristics\|Ch 16 §1–2, §5–9]] |

The 2022 and 2024 MAP 2s had no heuristics group, which is why P17 and P18 reach only 6 of 8.

## P1 Modelling a story problem

*MAP 1, every paper. The first group opens with it: two or three parts at 1.5 points each, sometimes followed by standalone 2-point model items.*

**Looks like:** a paragraph describing a business situation (lot-sizing, facility location, set covering, knapsacks with copies, cutting stock, Sudoku), then "the decision variables are…", "which constraint models…", "write the objective", or "'any objective function can be considered': true or false?". Standalone items ask you to pick a whole small model (knapsack), one equation (inventory balance, earliness–tardiness) or a true statement about the travelling salesperson.

**Attack:**
1. Ask what must be decided about the main activity. That names the variables: their meaning, indices and type (continuous amount, integer count, yes/no binary) ([[l07-building-milp-models#1. A recipe for any model|Chapter 7 §1]]).
2. For a constraint option, read its "for every" index: it names who owns the limit (each bin, each period, each customer). The summed index plus the "for every" index must be the variable's indices.
3. Test each option on a tiny case: one item, one period, one customer. A wrong option usually double-counts or sums over the wrong index.
4. For "any objective works?": true only if the problem is pure feasibility, with nothing to minimise or maximise ([[l07-building-milp-models#2. Feasibility problems: when any objective works|Chapter 7 §2]]).
5. Match the story to the catalogue: knapsack family, location, lot-sizing, TSP, scheduling, cutting stock ([[l07-building-milp-models#3. Knapsacks: items, capacities and copies|§3]]–[[l07-building-milp-models#8. Cutting stock: count patterns, not cuts|§8]]).

**Traps:**
- Wrong variable type. Sudoku needs $x_{ijk} \in \{0, 1\}$, which none of the four options offered, so "none of the above, justify" was the key [EXAMS p213]. Copies of an item need bounded integers, $0 \le x_{ij} \le u_i$ [EXAMS p242].
- "Any objective works" was true for Sudoku and for the contiguous-ones problem, false for cutting stock, where the number of planks is minimised [EXAMS p213], [EXAMS p225], [EXAMS p237].
- Inventory balance is stock in plus production equals demand plus stock out, $s_{t-1} + x_t = d_t + s_t$. The distractors shift one index [EXAMS p258], [EXAMS p278].
- One 2022 item asked for the parts of a decision-making process ([[l01-how-or-works#2. From a messy situation to a recommendation|Chapter 1 §2]]) [EXAMS p226].

**Past questions:**
- [[map1-redo-2025-11-05#Q1a|2025 MAP 1 re-do Q1a]]–[[map1-redo-2025-11-05#Q1b|b]]: Wi-Fi hotspots as a set cover, variables and covering constraints [EXAMS p290]
- [[map1-2025-10-03#Q1a|2025 MAP 1 Q1a]]–[[map1-2025-10-03#Q1b|b]]: lot-sizing with setups, meaning of the variables and the period-2 demand constraint [EXAMS p278]
- [[map1-redo-2024-11-06#Q1a|2024 MAP 1 re-do Q1a]]–[[map1-redo-2024-11-06#Q1c|c]]: generalised assignment, variables, bin capacity, write the objective [EXAMS p262]; [[map1-redo-2024-11-06#Q5|Q5]]: TSP statements [EXAMS p263]
- [[map1-2024-10-04#Q1a|2024 MAP 1 Q1a]]–[[map1-2024-10-04#Q1c|c]]: capacitated facility location [EXAMS p257]; [[map1-2024-10-04#Q4|Q4]]: lot-sizing inventory balance [EXAMS p258]
- [[map1-redo-2023-11-06#Q1a|2023 MAP 1 re-do Q1a]]–[[map1-redo-2023-11-06#Q1c|c]]: multiple knapsack with copies; (c) explain why a constraint is needed [EXAMS p242]
- [[map1-2023-10-11#Q1a|2023 MAP 1 Q1a]]–[[map1-2023-10-11#Q1c|c]]: cutting stock [EXAMS p237]; [[map1-2023-10-11#Q4|Q4]]: pick the knapsack model; [[map1-2023-10-11#Q5|Q5]]: just-in-time earliness and tardiness [EXAMS p238]
- [[map1-redo-2022-11-14#Q1c|2022 MAP 1 re-do Q1c]]: "any objective works?" for the contiguous-ones problem [EXAMS p225]; [[map1-redo-2022-11-14#Q3|Q3]]: parts of a decision-making process; [[map1-redo-2022-11-14#Q5|Q5]]: TSP and subtour statements [EXAMS p226]
- [[map1-2022-10-17#Q1a|2022 MAP 1 Q1a]]–[[map1-2022-10-17#Q1c|c]]: Sudoku [EXAMS p213]
- Also, written out in full: bin packing with a profit objective in the [[final-2021-11-25#I.1|November 2021 exam I.1]] [EXAMS p199]; capacitated location with a minimum throughput in the [[final-2022-02-23#I.1|February 2022 exam I.1]] [EXAMS p205]
- Older papers asked for whole models: see [[l07-building-milp-models#Practice|Chapter 7's practice list]].

## P2 Rules between binary variables

*MAP 1, every paper, usually two items worth 1.5–2 points each.*

**Looks like:** "write a constraint that ensures…" or "which constraints model…" a rule between yes/no variables: if $y_1 = 1$ then $y_2$ or $y_3$; item $k$ if items $i$ and $j$; at most (or exactly) $k$ items; $z$ equals the product $xy$ or $xyz$; half of a product ("$z = 0$ if $x = y = 0$"); CNF transformation rules; what the satisfiability problem is for.

**Attack:**
1. Write the rule in logic, then as "clauses" in conjunctive normal form: each clause becomes "sum of its literals $\ge 1$", with $1 - x$ for a negated literal ([[l08-modelling-tricks#1. Rules between yes/no decisions|Chapter 8 §1]]).
2. Use the ready-made forms: "if $i$ then $j$ or $k$" is $x_i \le x_j + x_k$; "if $i$ and $j$ then $k$" is $x_i + x_j \le x_k + 1$; "at most $k$" is $\sum_j x_j \le k$; "exactly $k$" is $\sum_j x_j = k$.
3. For a product $z = \prod_j x_j$ of $n$ binaries: $z \le x_j$ for every $j$, and $z \ge \sum_j x_j - (n - 1)$ ([[l08-modelling-tricks#2. Products of binary variables|Chapter 8 §2]]).
4. For a half product, write only the side the question asks for.
5. Check your answer on every 0/1 combination of the two or three variables: it takes 30 seconds and catches sign errors.

**Traps:**
- Half products want one side only: "$z = 0$ if $x = y = 0$" is $z \le x + y$, and "$z = 1$ if $x = y = 1$" is $x + y \le z + 1$ [EXAMS p238], [EXAMS p243].
- In the product of $n$ binaries, the lower bound subtracts $n - 1$, not $n$. In 2023 no option had both halves right, so the key was "none of the above" [EXAMS p238].
- "At most $k$" ($\le k$) against "exactly $k$" ($= k$); distractors sum only up to $k$ or compare with $n$ [EXAMS p214], [EXAMS p258].
- In 2022 the lecturer accepted a second option for $xyz$ [EXAMS p225]. When two options look equivalent, test both on the 0/1 table.

**Past questions:**
- [[map1-redo-2025-11-05#Q1c|2025 MAP 1 re-do Q1c]]: if site $j$ is open, at least one neighbouring site is open [EXAMS p290]; [[map1-redo-2025-11-05#Q2|Q2]]: linearise $xyz$ [EXAMS p291]
- [[map1-2025-10-03#Q3|2025 MAP 1 Q3]]: if $y_1 = 1$ then $y_2$ or $y_3$ [EXAMS p279]
- [[map1-redo-2024-11-06#Q3|2024 MAP 1 re-do Q3]]: $z = 0$ if $x = 0$ or $y = 0$, with integer $z \le n$ [EXAMS p263]
- [[map1-2024-10-04#Q3|2024 MAP 1 Q3]]: exactly $k$ of $n$; [[map1-2024-10-04#Q5|Q5]]: purpose of the satisfiability problem [EXAMS p258]
- [[map1-redo-2023-11-06#Q2|2023 MAP 1 re-do Q2]]: $z = 1$ if $x = y = 1$; [[map1-redo-2023-11-06#Q4|Q4]]: at most $k$ items [EXAMS p243]
- [[map1-2023-10-11#Q2|2023 MAP 1 Q2]]: product of $n$ binaries; [[map1-2023-10-11#Q3|Q3]]: $z = 0$ if $x = y = 0$ [EXAMS p238]
- [[map1-redo-2022-11-14#Q2|2022 MAP 1 re-do Q2]]: linearise $xyz$ [EXAMS p225]; [[map1-redo-2022-11-14#Q4|Q4]]: item $k$ if items $i$ and $j$ [EXAMS p226]
- [[map1-2022-10-17#Q3|2022 MAP 1 Q3]]: at most $k$ items; [[map1-2022-10-17#Q5|Q5]]: CNF transformation rules [EXAMS p214]
- Also in the February 2022 exam: product of $n$ binaries ([[final-2022-02-23#II.1|II.1]]), and $xy$ via CNF ([[final-2022-02-23#II.2|II.2]]) [EXAMS p206].

## P3 Big-M switches and min-max

*MAP 1, six papers, 1.5–2 points per item.*

**Looks like:** "write big-M constraints that link $x_t$ and $y_t$, and give a value for M"; "suggest a value of M in $x \ge y + c - M(1 - z)$"; "which constraints are correct?" for job sequencing with setup times; the makespan $Z = \max_j C_j$; a run of $p$ contiguous ones among $n$ binaries.

**Attack:**
1. Decide which value of the binary should switch the constraint off, and attach $+M y$ or $+M(1 - y)$ so that it does ([[l08-modelling-tricks#4. Big-M: switching a constraint on and off|Chapter 8 §4]]).
2. Choose M as the largest violation possible when the constraint is off, computed from the data: a capacity, an upper bound, or a sum of constants.
3. For sequencing, check each option twice: once with the order variable at 1, once at 0. The active row must say "the second job starts after the first finishes, plus setup"; the other must be harmless ([[l07-building-milp-models#7. One machine, many jobs: scheduling|Chapter 7 §7]]).
4. For a maximum inside a minimisation (makespan), write $Z \ge C_j$ for every job ([[l08-modelling-tricks#6. "The largest of" and "the smallest of"|Chapter 8 §6]]).

**Traps:**
- M too small cuts off feasible points; the course's answers take the tightest safe value: the capacity $C$ in the lot-sizing link $x_t \le M y_t$, and $b + c$ in the 2025 re-do [EXAMS p278], [EXAMS p291].
- $Z \ge C_j$, not $Z \le C_j$: minimising pushes $Z$ down onto the largest $C_j$ [EXAMS p214].
- Sequencing options differ only in the sign of the M term or a missing $p_j$ or setup time. In 2024 two of the four rows were correct [EXAMS p263].
- Older papers asked for absolute values ($|t| = \max\{t, -t\}$, [[l08-modelling-tricks#7. Absolute values|Chapter 8 §7]]) and min-min objectives. The November 2021 and February 2022 exams each had an L1-norm statement question ([[final-2021-11-25#II.3|2021 II.3]], [[final-2022-02-23#II.3|2022 II.3]]), and 2021 one on min-min objectives ([[final-2021-11-25#II.2|2021 II.2]]) [EXAMS p200], [EXAMS p206].

**Past questions:**
- [[map1-redo-2025-11-05#Q3|2025 MAP 1 re-do Q3]]: suggest a value for M [EXAMS p291]
- [[map1-2025-10-03#Q1c|2025 MAP 1 Q1c]]: big-M link between production and setup, and the value of M [EXAMS p278]
- [[map1-redo-2024-11-06#Q4|2024 MAP 1 re-do Q4]]: sequencing with setups, which big-M rows are correct [EXAMS p263]
- [[map1-redo-2023-11-06#Q5|2023 MAP 1 re-do Q5]]: sequencing with setups [EXAMS p243]
- [[map1-redo-2022-11-14#Q1a|2022 MAP 1 re-do Q1a]]–[[map1-redo-2022-11-14#Q1b|b]]: $p$ contiguous ones, the auxiliary binaries and the big-M pair [EXAMS p225]
- [[map1-2022-10-17#Q4|2022 MAP 1 Q4]]: linearising the makespan [EXAMS p214]

## P4 Integer values from binaries

*MAP 1, five papers, always 1.5 points, multiple choice.*

**Looks like:** "an integer variable $0 \le x \le u$ can be represented as…", "$x \in \{2, 3, 4, 7\}$ using binaries", "$x \in [0, 2] \cup [4, 7.5]$", or "$x = y_1 + 2y_2 + \dots + 5y_5$ with $\sum y = 1$ is…".

**Attack:**
1. Name the method in each option: binary expansion ($x = \sum_i 2^{i-1} y_i$), one switch per allowed value ($x = \sum_v v\,y_v$, $\sum_v y_v = 1$), or one switch per interval ([[l08-modelling-tricks#3. Integer and discrete values from binaries|Chapter 8 §3]]).
2. Check the details: are the $y$ binary? Is there exactly one switch on? How many bits ($\lceil \log_2(u + 1) \rceil$)? Is $x \le u$ still imposed?
3. Plug in the smallest and largest allowed values, and one forbidden value, to see what each option allows.

**Traps:**
- The binary expansion is right only with $y_i \in \{0, 1\}$; with $y_i \ge 0$ it allows anything [EXAMS p214].
- One switch per value with $\sum y = 1$ forces one value on, so $x = \sum_i i\,y_i$ is an integer from 1 to 5, not 0 to 5: the 2024 key was "none of the above" [EXAMS p263].
- Two correct options are common: both interval formulations were ticked in 2024, and two of the four expansions in 2025 [EXAMS p258], [EXAMS p277–278].

**Past questions:**
- [[map1-2025-10-03#Q2|2025 MAP 1 Q2]]: integer $0 \le x \le u$ with binaries [EXAMS p278]
- [[map1-redo-2024-11-06#Q2|2024 MAP 1 re-do Q2]]: what $x = y_1 + 2y_2 + \dots + 5y_5$ with $\sum y = 1$ is [EXAMS p263]
- [[map1-2024-10-04#Q2|2024 MAP 1 Q2]]: $x \in [0, 2] \cup [4, 7.5]$ [EXAMS p258]
- [[map1-redo-2023-11-06#Q3|2023 MAP 1 re-do Q3]]: $x \in \{2, 3, 4, 7\}$ [EXAMS p243]
- [[map1-2022-10-17#Q2|2022 MAP 1 Q2]]: binary expansion of $0 \le x \le u$ [EXAMS p214]
- Also: $x \in \{0, 1, 2, 3\}$ in the [[final-2021-11-25#II.1|November 2021 exam II.1]] [EXAMS p200].

## P5 LP theory statements

*MAP 1, every paper: one multiple-choice item of 1.5–2 points, usually the first question of the solving group.*

**Looks like:** "which statements are correct?" about weak and strong duality, the four possible primal–dual outcomes, complementary slackness, when the primal or the dual simplex is used, where the dual values sit in an optimal tableau, or what an LP in "standard maximisation form" needs before the simplex can start.

**Attack:**
1. Duality claims: the max problem's value never exceeds the min problem's; equal values mean both are optimal; the outcomes are both optimal, one unbounded and the other infeasible, or both infeasible ([[l05-duality#3. Weak and strong duality|Chapter 5 §3]], [[l05-duality#4. The four possible outcomes|§4]]).
2. Complementary slackness is the test that a feasible primal–dual pair is optimal, and the shortcut to the dual solution ([[l05-duality#5. Complementary slackness: the dual solution for free|Chapter 5 §5]]).
3. Simplex choice: primal simplex when the tableau is feasible but not optimal, dual simplex when it is optimal but infeasible ([[l06-dual-simplex-and-reoptimisation#2. Optimal but infeasible|Chapter 6 §2]]).
4. Reading the dual: in an optimal max tableau with $\le$ constraints, the dual values are the $z_j - c_j$ entries under the slack columns ([[l05-duality#6. Reading the dual solution from the optimal tableau|Chapter 5 §6]]).
5. Simplex start: add one non-negative slack per $\le$ constraint ([[l03-simplex-method#3. From inequalities to equations: slack variables|Chapter 3 §3]]).

**Traps:**
- The options swap the two simplex methods' situations [EXAMS p215], [EXAMS p259].
- "If the primal is feasible, the dual is infeasible" is false: a feasible primal can have an optimal dual. Check each claim against the four cases [EXAMS p279].
- "Standard maximisation form" is ambiguous between the textbook and the slides; the 2025 key took the textbook reading, add a slack to each constraint ([[l04-simplex-tableau#Practice|Chapter 4's practice]]) [EXAMS p291].

**Past questions:**
- [[map1-redo-2025-11-05#Q4|2025 MAP 1 re-do Q4]]: can the simplex start on an LP in standard maximisation form? [EXAMS p291]
- [[map1-2025-10-03#Q4|2025 MAP 1 Q4]]: primal–dual statements for a max primal [EXAMS p279]
- [[map1-redo-2024-11-06#II.1|2024 MAP 1 re-do II.1]]: reading the dual from an optimal primal tableau [EXAMS p264]
- [[map1-2024-10-04#II.1|2024 MAP 1 II.1]]: when a dual-simplex iteration is done [EXAMS p259]
- [[map1-redo-2023-11-06#II.1|2023 MAP 1 re-do II.1]]: duality statements [EXAMS p244]
- [[map1-2023-10-11#II.1|2023 MAP 1 II.1]]: weak and strong duality [EXAMS p239]
- [[map1-redo-2022-11-14#II.1|2022 MAP 1 re-do II.1]]: what complementary slackness is used for [EXAMS p227]
- [[map1-2022-10-17#II.1|2022 MAP 1 II.1]]: primal against dual simplex [EXAMS p215]
- Also: "when is the dual simplex used?" in the [[final-2021-11-25#II.5|November 2021 exam II.5]] [EXAMS p201].

## P6 Knapsack DP graph

*MAP 1, every paper, 2–2.5 points.*

**Looks like:** a 4- or 5-item knapsack with its dynamic-programming network drawn: $s$, one layer per item with states $j^k$ ($k$ = capacity used), then $t$. "What is the label of state $4^4$?" (four [predecessor, value] options) or, since 2024, "which path is optimal?".

**Attack:**
1. **Label of a state:** find the (at most two) arcs into it: a skip arc from the same superscript, a take arc from $k - w_j$. Value = the better of (tail's value + arc value) ([[l09-knapsack-and-dynamic-programming#3. Labels: the longest path, one layer at a time|Chapter 9 §3]]).
2. You need the tail states' values: compute only the labels on the way there, left to right.
3. **Optimal path:** decode each option into its items (item $j$ is taken where the superscript jumps at layer $j$), check the weight, add the values, take the largest ([[l09-knapsack-and-dynamic-programming#4. The MAP question, worked: which path is optimal?|Chapter 9 §4]]).
4. For "label of $t$": the best value over the last layer, with that state as predecessor.

**Traps:**
- The same paths come back with new values and a new answer: October and November 2024 had identical options and different keys [EXAMS p259], [EXAMS p264]. Compute, don't remember.
- The losing candidate is usually among the options, and so is a label that names the state as its own predecessor [EXAMS p215].
- A take arc into $j^k$ comes from $(j-1)^{k - w_j}$; an option naming any other predecessor is impossible (Claude).

**Past questions:**
- [[map1-redo-2025-11-05#Q5|2025 MAP 1 re-do Q5]]: optimal path [EXAMS p291]
- [[map1-2025-10-03#Q5|2025 MAP 1 Q5]]: optimal path [EXAMS p279]
- [[map1-redo-2024-11-06#II.2|2024 MAP 1 re-do II.2]]: optimal path [EXAMS p264]
- [[map1-2024-10-04#II.2|2024 MAP 1 II.2]]: optimal path [EXAMS p259]
- [[map1-redo-2023-11-06#II.2|2023 MAP 1 re-do II.2]]: label of $t$ [EXAMS p244]
- [[map1-2023-10-11#II.2|2023 MAP 1 II.2]]: label of $4^4$ [EXAMS p239]
- [[map1-redo-2022-11-14#II.2|2022 MAP 1 re-do II.2]]: label of $4^4$ [EXAMS p227]
- [[map1-2022-10-17#II.2|2022 MAP 1 II.2]]: label of $4^3$ [EXAMS p215]
- Also: a statement question on the layers in the [[final-2022-02-23#II.5|February 2022 exam II.5]] [EXAMS p207]
- Older full solves: [[l09-knapsack-and-dynamic-programming#Practice|Chapter 9's practice list]].

## P7 LP optimum from a drawing

*MAP 1 (and the 2022 and 2024 MAP 2s), seven papers, 1–1.5 points. Always part (a) of the drawn integer program.*

**Looks like:** a two-variable integer program with its constraint lines and objective drawn (no shading), and "the linear programming relaxation solution is:" with four points, sometimes plus "the problem is unbounded".

**Attack:**
1. For each line, decide which side the constraint keeps: test the origin ([[l02-lp-models-and-graphical-method#5. Drawing a constraint|Chapter 2 §5]]).
2. Find the corners of the region; get exact coordinates by solving the two line equations, not by reading the grid.
3. Evaluate the objective at the corners, or slide the objective line ([[l02-lp-models-and-graphical-method#7. Finding the optimum by sliding the objective line|Chapter 2 §7]]).
4. If the region is open in the direction the objective improves, the answer is "unbounded" ([[l02-lp-models-and-graphical-method#8. When there's no single best point|Chapter 2 §8]]).

**Traps:**
- The 2025 re-do flipped both inequality signs of a known instance, so the region opened upwards and the key was "unbounded" [EXAMS p289], [EXAMS p292].
- Options include infeasible points and integer points that look right on the grid: check every constraint.
- The same instances recur: max $2x_1 + 5x_2$ on $2x_1 + 3x_2 \le 6$, $x_1 - x_2 \ge -1$ gives $(\tfrac35, \tfrac85)$ in three papers [EXAMS p265], [EXAMS p267], [EXAMS p280].

**Past questions:**
- [[map1-redo-2025-11-05#Q6a|2025 MAP 1 re-do Q6a]] [EXAMS p292]
- [[map1-2025-10-03#Q6a|2025 MAP 1 Q6a]] [EXAMS p280]
- [[map2-redo-2024-11-06#I.1a|2024 MAP 2 re-do I.1a]] [EXAMS p273]
- [[map2-2024-10-22#I.1a|2024 MAP 2 I.1a]] [EXAMS p267]
- [[map2-redo-2022-11-14#I.1a|2022 MAP 2 re-do I.1a]] [EXAMS p231]
- [[map2-2022-10-31#I.1a|2022 MAP 2 I.1a]] [EXAMS p219]
- [[map1-2022-10-17#II.3a|2022 MAP 1 II.3a]] [EXAMS p216]

## P8 Branch-and-bound subproblems

*MAP 1, seven papers, two parts of 2 points (2.5 for the 2022 root box).*

**Looks like:** the drawn integer program plus a partly built tree (boxes with the LP point, $z$, $z^{LB}$, $z^{UB}$). "If we solve the subproblem from branching on $x_1 \le 1$ from P4 next, which statements are correct?" Options: infeasible; integer optimum; fractional optimum; no need to solve it (or "branching this way makes no sense").

**Attack:**
1. Collect every constraint on the path from the root to the new node: the originals, each ancestor's bound, the new bound ([[l10-branch-and-bound#7. The MAP question: what happens to this subproblem?|Chapter 10 §7]]).
2. Check "no need" first: is the bound the floor or ceiling of the parent's fractional value? Is the parent already pruned by bound ([[l10-branch-and-bound#4. Bounds and the three ways a subproblem dies|Chapter 10 §4]])?
3. Check "infeasible": do the bounds contradict the constraints?
4. Otherwise solve the small LP on the picture: corners, best value, then integer or fractional.
5. Note the sense: in a minimisation, LP values are lower bounds and the incumbent is the upper bound ([[l10-branch-and-bound#1. The LP relaxation: an optimistic bound|Chapter 10 §1]]).

**Traps:**
- Forgetting an ancestor's bound: in the 2025 re-do, $x_1 \ge 2$ plus the inherited $x_1 \le 2$ and $x_2 \ge 1$ is impossible [EXAMS p293–294].
- A branch like $x_2 \le 0$ from $x_2 = \tfrac85$ skips the integers between, so the key was "makes no sense" [EXAMS p265].
- The October 2025 MAP 1 tree is a minimisation [EXAMS p281–282].
- An objective parallel to a constraint makes a whole edge optimal; the paper reports one end [EXAMS p293].

**Past questions:**
- [[map1-redo-2025-11-05#Q7a|2025 MAP 1 re-do Q7a]]–[[map1-redo-2025-11-05#Q7b|b]] [EXAMS p293–294]
- [[map1-2025-10-03#Q7a|2025 MAP 1 Q7a]]–[[map1-2025-10-03#Q7b|b]] (a minimisation) [EXAMS p281–282]
- [[map1-redo-2024-11-06#II.3a|2024 MAP 1 re-do II.3a]]–[[map1-redo-2024-11-06#II.3b|b]] [EXAMS p265]
- [[map1-2024-10-04#II.3a|2024 MAP 1 II.3a]]–[[map1-2024-10-04#II.3b|b]] [EXAMS p260]
- [[map1-redo-2023-11-06#II.3a|2023 MAP 1 re-do II.3a]]–[[map1-redo-2023-11-06#II.3b|b]] [EXAMS p245]
- [[map1-redo-2022-11-14#II.3a|2022 MAP 1 re-do II.3a]]–[[map1-redo-2022-11-14#II.3b|b]] [EXAMS p228]
- [[map1-2022-10-17#II.3b|2022 MAP 1 II.3b]]: fill in the root node's box [EXAMS p216]
- Older papers drew the whole tree: [[l10-branch-and-bound#Practice|Chapter 10's practice list]].

## P9 Valid inequalities and cuts

*MAP 1 (and the 2022 and 2024 MAP 2s), seven papers, 1.5–2.5 points per item.*

**Looks like:** on the drawn integer program: "is $-3x_1 + x_2 \le 3$ valid and/or a cut?"; "the constraints of the convex hull are the original ones and…"; "the Chvátal–Gomory procedure with multipliers 1 and $\tfrac23$ gives…"; "present a valid inequality (or a cut) and justify"; "the Chvátal–Gomory method is used for…".

**Attack:**
1. List the integer points of the region (the picture shows the grid).
2. **Valid?** Every integer point satisfies it. **A cut?** Valid, and the current LP optimum breaks it ([[l11-cutting-planes-and-preprocessing#1. Valid inequalities, cuts and the convex hull|Chapter 11 §1]]).
3. **Convex hull:** draw the rubber band around the integer points and read off its edges; pick the option whose extra constraints are exactly those edges.
4. **Chvátal–Gomory:** turn every constraint into $\le$, multiply by the non-negative multipliers, add, round the left coefficients down, then the right side down ([[l11-cutting-planes-and-preprocessing#2. The Chvátal–Gomory procedure: combine, then round|Chapter 11 §2]]).
5. **"Present a cut":** the easiest is often a bound such as $x_2 \le 1$ when no integer point has $x_2 \ge 2$ and the LP optimum has $x_2 > 1$; justify in one line with both facts ([[l11-cutting-planes-and-preprocessing#Putting it together|Chapter 11, Putting it together]]).

**Traps:**
- "Valid but not a cut" is a frequent key: check the LP optimum against it [EXAMS p219].
- A $\ge$ constraint must be multiplied by $-1$ before combining; the 2025 handwritten answer slipped on exactly this sign [EXAMS p292].
- Chvátal–Gomory always gives a valid inequality, but not always a cut: "generating valid inequalities" was the key, not "generating cuts" [EXAMS p274].
- In 2022 the lecturer accepted two answers: the procedure's $2x_2 \le 5$ and the tighter $x_2 \le 2$ [EXAMS p220].

**Past questions:**
- [[map1-redo-2025-11-05#Q6b|2025 MAP 1 re-do Q6b]]: present a valid inequality [EXAMS p292]
- [[map1-2025-10-03#Q6b|2025 MAP 1 Q6b]]: present a cut [EXAMS p280]
- [[map2-redo-2024-11-06#I.1b|2024 MAP 2 re-do I.1b]]: present a cut [EXAMS p273]; [[map2-redo-2024-11-06#I.1c|I.1c]]: what Chvátal–Gomory is for [EXAMS p274]
- [[map2-2024-10-22#I.1b|2024 MAP 2 I.1b]]: give a valid inequality [EXAMS p267]; [[map2-2024-10-22#I.1c|I.1c]]: convex hull [EXAMS p268]
- [[map1-2023-10-11#II.3a|2023 MAP 1 II.3a]]–[[map1-2023-10-11#II.3b|b]]: valid and/or a cut; convex hull [EXAMS p240]
- [[map2-redo-2022-11-14#I.1b|2022 MAP 2 re-do I.1b]]: valid and/or a cut [EXAMS p231]; [[map2-redo-2022-11-14#I.1c|I.1c]]: convex hull [EXAMS p232]
- [[map2-2022-10-31#I.1b|2022 MAP 2 I.1b]]: valid and/or a cut [EXAMS p219]; [[map2-2022-10-31#I.1c|I.1c]]: convex hull; [[map2-2022-10-31#I.1d|I.1d]]: Chvátal–Gomory with given multipliers [EXAMS p220]
- Also: "what is a cut?" in the [[final-2021-11-25#II.4|November 2021 exam II.4]] [EXAMS p201]; "branch-and-bound plus cuts is called…" in the [[final-2022-02-23#II.4|February 2022 exam II.4]] ([[l11-cutting-planes-and-preprocessing#6. Branch-and-cut|Chapter 11 §6]]) [EXAMS p207].

## P10 Shortest-path labels

*MAP 2, every paper. Usually question 1: "the label of node 6", 2.5 points.*

**Looks like:** a small directed network (six nodes) with arc costs; "which is the label of node 6?" with options like $[4, 11]$, $[5, 12]$ (predecessor, distance). Variants: statements about negative cycles, and in 2025 "for which values of $c$ can arc (3, 4) be removed without changing the answer?".

**Attack:**
1. Run Dijkstra in the course's notation: labels $[\text{pred}, d]$, make the smallest temporary label permanent, scan its arcs ([[l13-shortest-paths-and-max-flow#1. Dijkstra: labels that become permanent|Chapter 13 §1]]).
2. Compute $d(6)$ first; it usually rules out two options at once. Then find which arc into node 6 achieves it.
3. With negative costs, use Bellman–Ford, which also detects negative cycles ([[l13-shortest-paths-and-max-flow#2. Bellman–Ford: labels that stay temporary until the end|Chapter 13 §2]]).
4. Sensitivity: best route avoiding the arc (a number) against best route through it (a formula in $c$); solve the inequality ([[l13-shortest-paths-and-max-flow#3. Will the shortest path survive a change?|Chapter 13 §3]]).

**Traps:**
- Ties: two predecessors can give the same distance. The 2024 MAP 2 accepted both [EXAMS p268].
- The options pair a right distance with a wrong predecessor, and the other way round.
- Dijkstra doesn't handle negative arcs; a negative cycle can make the problem unbounded [EXAMS p269].

**Past questions:**
- [[map2-redo-2025-11-05#Q2|2025 MAP 2 re-do Q2]]: for which $c$ does removing arc (3, 4) change nothing? [EXAMS p296]
- [[map2-2025-10-20#Q1|2025 MAP 2 Q1]]: label of node 6 [EXAMS p284]
- [[map2-redo-2024-11-06#II.1|2024 MAP 2 re-do II.1]]: label of node 6 [EXAMS p274]
- [[map2-2024-10-22#II.1|2024 MAP 2 II.1]]: label of node 6 [EXAMS p268]; [[map2-2024-10-22#II.4|II.4]]: negative-cost cycles [EXAMS p269]
- [[map2-redo-2023-11-06#I.1|2023 MAP 2 re-do I.1]]: label of node 6 [EXAMS p252]
- [[map2-2023-10-25#I.1|2023 MAP 2 I.1]]: label of node 6 [EXAMS p247]
- [[map2-redo-2022-11-14#II.1|2022 MAP 2 re-do II.1]]: label of node 6 [EXAMS p232]
- [[map2-2022-10-31#II.1|2022 MAP 2 II.1]]: label of node 6 [EXAMS p220]
- Also: Bellman–Ford statements in the [[final-2021-11-25#III.1|November 2021 exam III.1]], Dijkstra statements in the [[final-2022-02-23#III.3|February 2022 exam III.3]] [EXAMS p201], [EXAMS p208].

## P11 Maximum flow and minimum cut

*MAP 2, five papers, 2–2.5 points.*

**Looks like:** a small network with arc capacities, source 1, sink 5 or 6; "the value of the maximum flow / minimum cut is" (four numbers), or "indicate the arcs of the minimum cut and its value" (written).

**Attack:**
1. Guess a small cut: a set $S$ containing the source; its capacity is the sum over arcs from $S$ to the rest ([[l13-shortest-paths-and-max-flow#5. The minimum cut: the bottleneck that proves you're done|Chapter 13 §5]]).
2. Find a flow of that value with a few augmenting paths ([[l13-shortest-paths-and-max-flow#4. Maximum flow: the residual network and Ford–Fulkerson|Chapter 13 §4]]). Flow value = cut capacity proves both are optimal.
3. If you can't match them, run Ford–Fulkerson properly: the nodes reachable from the source in the final residual network form $S$.
4. For a written answer, list the arcs from $S$ to $T$ and the value.

**Traps:**
- Arcs from $T$ back into $S$ don't count in the capacity. The 2025 official answer lists one such arc anyway, but its value 20 is right ([[gaps]]) [EXAMS p284].
- "Max flow = capacity of the minimum cut", not the maximum cut [EXAMS p207].
- Read the arrow directions; an arc drawn between two cut sides may point the wrong way.

**Past questions:**
- [[map2-redo-2025-11-05#Q1|2025 MAP 2 re-do Q1]]: maximum-flow value [EXAMS p296]
- [[map2-2025-10-20#Q2|2025 MAP 2 Q2]]: arcs and value of the minimum cut [EXAMS p284]
- [[map2-redo-2024-11-06#II.3|2024 MAP 2 re-do II.3]]: arcs of the minimum cut [EXAMS p275]
- [[map2-2023-10-25#I.3|2023 MAP 2 I.3]]: value of the minimum cut [EXAMS p248]
- [[map2-redo-2022-11-14#II.2|2022 MAP 2 re-do II.2]]: value of the minimum cut [EXAMS p232]
- Also: Ford–Fulkerson statements in the [[final-2022-02-23#III.1|February 2022 exam III.1]] [EXAMS p207].

## P12 Feasible flow with bounds

*MAP 2, every paper, 1.5–2 points, mostly a short written answer.*

**Looks like:** a five-node network with $[l, u]$ on each arc and supplies $b_i$ on the nodes (or a circulation, all $b_i = 0$). "Indicate a feasible flow", "is this flow feasible? Justify", "which supplies make this flow feasible?", or statements such as "the flow on (1, 3) is at least 2". Once, the definition of a totally unimodular matrix.

**Attack:**
1. Write the balance at each node: flow out minus flow in equals $b_i$ ([[l12-network-flows#1. A network with costs, bounds and supplies|Chapter 12 §1]]).
2. **Checking a given flow:** every arc within $[l, u]$, then every node balanced ([[l12-network-flows#3. Is this flow feasible?|Chapter 12 §3]]).
3. **Building a flow:** start with forced values: arcs whose lower bound is positive, and nodes with only one way in or out. Then route the remaining supply along arcs with room.
4. **Choosing supplies:** compute out − in at each node for the given flow.
5. Write the full list of arc flows, zeros included.

**Traps:**
- A flow below a lower bound is infeasible even if every node balances: the 2022 circulation failed on $x_{24} = 1 < 2$ [EXAMS p221].
- Sign convention: positive $b_i$ is a supply, negative a demand [EXAMS p285].
- Usually several flows work, and any one is accepted; the 2023 re-do's answer says so [EXAMS p252].
- TU: every square sub-determinant is 0, +1 or −1 ([[l12-network-flows#4. Why the answer comes out in whole units|Chapter 12 §4]]) [EXAMS p248].

**Past questions:**
- [[map2-redo-2025-11-05#Q3|2025 MAP 2 re-do Q3]]: a feasible flow for given supplies [EXAMS p297]
- [[map2-2025-10-20#Q3|2025 MAP 2 Q3]]: supplies that make a given flow feasible [EXAMS p285]
- [[map2-redo-2024-11-06#II.4|2024 MAP 2 re-do II.4]]: statements about a network with bounds [EXAMS p275]
- [[map2-2024-10-22#II.3|2024 MAP 2 II.3]]: a feasible flow [EXAMS p269]
- [[map2-redo-2023-11-06#I.2|2023 MAP 2 re-do I.2]]: a feasible flow [EXAMS p252]
- [[map2-2023-10-25#I.2|2023 MAP 2 I.2]]: a feasible flow [EXAMS p247]; [[map2-2023-10-25#I.4|I.4]]: definition of a totally unimodular matrix [EXAMS p248]
- [[map2-redo-2022-11-14#II.3|2022 MAP 2 re-do II.3]]: a feasible flow [EXAMS p233]
- [[map2-2022-10-31#II.2|2022 MAP 2 II.2]]: is this circulation feasible? [EXAMS p221]

## P13 Assignment, transportation and spanning trees

*MAP 2, six papers. One of these per paper (two parts in 2022 and the 2023 re-do), 1.5–2.5 points each.*

**Looks like:** a 4×4 cost matrix and "the optimal value is" (four numbers); a statement about a Hungarian step; a small undirected network and "the cost of the minimum spanning tree is"; how to adapt Kruskal to a *maximum* spanning tree; why one of Dantzig's transportation multipliers can be fixed.

**Attack:**
1. **Assignment value:** subtract row minima, then column minima. The total subtracted is a lower bound; if you can frame $n$ independent zeros, it's the optimum ([[l14-transportation-assignment-mst#3. The assignment problem and the Hungarian algorithm|Chapter 14 §3]]).
2. If you can't frame $n$ zeros, cover the zeros with the fewest lines, shift by the smallest uncovered number, and frame again.
3. **Spanning tree:** Kruskal: sort the edges, take the cheapest that doesn't close a cycle, stop at (nodes − 1) edges ([[l14-transportation-assignment-mst#5. Kruskal's algorithm for the minimum spanning tree|Chapter 14 §5]]).
4. **Transportation statements:** the multipliers are the duals of the supply and demand equations; one can be fixed because one equation is redundant ([[l14-transportation-assignment-mst#2. Dantzig's method: multipliers, reduced costs and one cycle|Chapter 14 §2]]).

**Traps:**
- The row-plus-column bound is the answer only if $n$ independent zeros can be framed; otherwise the optimum is higher (Claude).
- Subtracting a constant from a row or column never changes the optimal assignment [EXAMS p274].
- Maximum spanning tree: sort the other way, still skip cycles [EXAMS p222].

**Past questions:**
- [[map2-redo-2025-11-05#Q4|2025 MAP 2 re-do Q4]]: assignment, optimal value [EXAMS p297]
- [[map2-2025-10-20#Q4|2025 MAP 2 Q4]]: minimum spanning tree cost [EXAMS p285]
- [[map2-redo-2024-11-06#II.2|2024 MAP 2 re-do II.2]]: effect of subtracting column minima [EXAMS p274]
- [[map2-2024-10-22#II.2|2024 MAP 2 II.2]]: assignment, optimal value [EXAMS p268]
- [[map2-redo-2023-11-06#I.3|2023 MAP 2 re-do I.3]]: assignment, optimal value; [[map2-redo-2023-11-06#I.4|I.4]]: why one multiplier can be fixed [EXAMS p253]
- [[map2-2022-10-31#II.3|2022 MAP 2 II.3]]: minimum spanning tree cost [EXAMS p221]; [[map2-2022-10-31#II.4|II.4]]: adapt Kruskal to a maximum spanning tree [EXAMS p222]
- Also: Hungarian and Kruskal statements in the November 2021 exam ([[final-2021-11-25#III.2|III.2]], [[final-2021-11-25#III.3|III.3]]), Dantzig's method in the [[final-2022-02-23#III.2|February 2022 exam III.2]] [EXAMS p201–202], [EXAMS p208].

## P14 Dominance and dominating cones

*MAP 2, six papers, 2–2.5 points.*

**Looks like:** "a bi-objective problem with two minimisation objectives has the solutions (15, 9), (11, 10), (12, 12), …: which statements are correct?" ("$(12, 12)$ is dominated"…); "the dominating cone in the decision space is defined as" for two linear objectives; two three-objective vectors with no senses given.

**Attack:**
1. Read each objective's direction first ([[l15-multi-objective-optimisation#2. Dominance: when one outcome is simply better|Chapter 15 §2]]).
2. A vector is dominated if another is at least as good in every objective and strictly better in one. Compare each candidate against all the others.
3. **Cone:** for objectives $c^k x$, the dominating directions $d$ satisfy $c^k d \ge 0$ for every max objective and $c^k d \le 0$ for every min objective ([[l15-multi-objective-optimisation#3. Efficient solutions and the dominating cone|Chapter 15 §3]]).
4. If the senses aren't given, dominance can't be decided: pick that option.

**Traps:**
- The papers alternate max and min: 2025 MAP 2 maximised, its re-do minimised [EXAMS p286], [EXAMS p298].
- "Cannot be established" and "not enough information" were the keys when the senses were missing [EXAMS p269], [EXAMS p276].
- The cone's inequality signs follow the senses: $\ge 0$ for max in 2023, $\le 0$ for min in the re-do [EXAMS p249], [EXAMS p253].

**Past questions:**
- [[map2-redo-2025-11-05#Q5|2025 MAP 2 re-do Q5]]: dominated vectors, two min objectives [EXAMS p298]
- [[map2-2025-10-20#Q5|2025 MAP 2 Q5]]: dominated vectors, two max objectives [EXAMS p286]
- [[map2-redo-2024-11-06#III.2|2024 MAP 2 re-do III.2]]: dominating cone, senses not given [EXAMS p276]
- [[map2-2024-10-22#III.1|2024 MAP 2 III.1]]: two three-objective vectors, senses not given [EXAMS p269]
- [[map2-redo-2023-11-06#II.1|2023 MAP 2 re-do II.1]]: dominated vectors (max); [[map2-redo-2023-11-06#II.2|II.2]]: dominating cone (min) [EXAMS p253]
- [[map2-2023-10-25#II.2|2023 MAP 2 II.2]]: dominating cone (max); [[map2-2023-10-25#II.3|II.3]]: dominated vectors (min) [EXAMS p249]

## P15 Supported vectors and scalarising methods

*MAP 2, every paper, one or two items of 2–2.5 points.*

**Looks like:** a criterion-space plot with non-dominated vectors $z^1, \dots, z^5$, then "which vectors are unsupported?", "which can the weighted-sum method find?", "which can the ε-constraint method find?", statements about either method, or (2025 re-do) "with this achievement function, weights and reference point, which vector is optimal?".

**Attack:**
1. Draw the outer outline through the points (the upper-right boundary for two max objectives). Points on it are supported; points in a dent are unsupported ([[l15-multi-objective-optimisation#6. Supported and unsupported non-dominated vectors|Chapter 15 §6]]).
2. Weighted sums find only supported vectors ([[l15-multi-objective-optimisation#7. Weighted sums and dichotomic search|Chapter 15 §7]]).
3. The ε-constraint method finds supported and unsupported vectors of integer problems ([[l15-multi-objective-optimisation#8. The ε-constraint method|Chapter 15 §8]]).
4. For an achievement function, compute each vector's largest weighted gap to the reference point; the smallest wins, and the tiny $\rho$ term breaks ties ([[l15-multi-objective-optimisation#9. Achievement functions: aim at a reference point|Chapter 15 §9]]).

**Traps:**
- Unsupported doesn't mean dominated: every point on the plot is non-dominated.
- "Finds unsupported vectors" is true for the ε-constraint method, false for weighted sums [EXAMS p223], [EXAMS p286]. In the 2025 re-do the ε-constraint key was "all of them" [EXAMS p298].
- A point exactly on the segment between its two neighbours is on the outline, so it's supported; only points strictly inside a dent are unsupported ([[l15-multi-objective-optimisation#6. Supported and unsupported non-dominated vectors|Chapter 15 §6]]).
- The slides subtract the $\rho$ term, the standard form adds it; it hasn't changed a MAP answer ([[gaps]]).

**Past questions:**
- [[map2-redo-2025-11-05#Q6a|2025 MAP 2 re-do Q6a]]: what the ε-constraint method can find; [[map2-redo-2025-11-05#Q6b|Q6b]]: achievement function, which vector is optimal [EXAMS p298]
- [[map2-2025-10-20#Q6a|2025 MAP 2 Q6a]]: what the weighted-sum method can find; [[map2-2025-10-20#Q6b|Q6b]]: ε-constraint statements [EXAMS p286]
- [[map2-redo-2024-11-06#III.1|2024 MAP 2 re-do III.1]]: weighted-sum statements [EXAMS p276]
- [[map2-2024-10-22#III.3|2024 MAP 2 III.3]]: which vectors are unsupported? [EXAMS p270]
- [[map2-redo-2023-11-06#II.3|2023 MAP 2 re-do II.3]]: unsupported vectors and ε-constraint statements [EXAMS p254]
- [[map2-2023-10-25#II.1|2023 MAP 2 II.1]]: weighted-sum statements [EXAMS p248]; [[map2-2023-10-25#II.4|II.4]]: which vectors are unsupported? [EXAMS p249]
- [[map2-redo-2022-11-14#III.1|2022 MAP 2 re-do III.1]]: unsupported vectors and ε-constraint statements [EXAMS p233]
- [[map2-2022-10-31#III.1|2022 MAP 2 III.1]]: which vectors are unsupported? [EXAMS p222]; [[map2-2022-10-31#III.3|III.3]]: ε-constraint statements [EXAMS p223]
- Also: ε-constraint statements in the [[final-2021-11-25#IV.2|November 2021 exam IV.2]], achievement functions in the [[final-2022-02-23#IV.2|February 2022 exam IV.2]] [EXAMS p202], [EXAMS p209].

## P16 Multi-objective labels and rules

*MAP 2, five papers, 1.5–2.5 points.*

**Looks like:** mostly a bi-objective knapsack with its DP network drawn, each arc carrying a pair of values: "which are the labels of state $4^3$?" with options like $[3^0, (5, 9)]$ and $[3^3, (10, 8)]$. Once (2024) two rule questions: which arc enters in the bi-objective network simplex, and when a label becomes permanent in multi-objective label setting.

**Attack:**
1. As in P6, find the arcs into the state, but carry value pairs: each incoming path gives a candidate label [predecessor, (value 1, value 2)] ([[l15-multi-objective-optimisation#10. Bi-objective knapsack: dynamic programming with several labels|Chapter 15 §10]]).
2. Keep every candidate that no other candidate dominates; a state can keep two or more labels.
3. **Entering arc:** among arcs that would improve objective 2, take the largest ratio $|\bar c^2 / \bar c^1|$ ([[l15-multi-objective-optimisation#5. The bi-objective network simplex, briefly|Chapter 15 §5]]).
4. **Permanent label:** the lexicographic minimum among the temporary labels ([[l15-multi-objective-optimisation#11. Bi-objective shortest paths, briefly|Chapter 15 §11]]).

**Traps:**
- Picking one "best" label: when neither pair dominates the other, both stay. The 2025 re-do's key had two letters [EXAMS p295], [EXAMS p299].
- The entering arc isn't the one with the most negative $\bar c^2$; the 2024 key was "none of the above: compute the ratios" [EXAMS p270].

**Past questions:**
- [[map2-redo-2025-11-05#Q7|2025 MAP 2 re-do Q7]]: labels of a state [EXAMS p299]
- [[map2-2025-10-20#Q7|2025 MAP 2 Q7]]: labels of a state [EXAMS p287]
- [[map2-2024-10-22#III.2|2024 MAP 2 III.2]]: bi-objective network flow, which arc enters [EXAMS p270]; [[map2-2024-10-22#III.4|III.4]]: when a label becomes permanent [EXAMS p271]
- [[map2-redo-2022-11-14#III.2|2022 MAP 2 re-do III.2]]: labels of a state [EXAMS p234]
- [[map2-2022-10-31#III.2|2022 MAP 2 III.2]]: labels of a state [EXAMS p223]
- Also: entering rules in the [[final-2021-11-25#IV.1|November 2021]] (network simplex) and [[final-2022-02-23#IV.1|February 2022]] (simplex) exams, IV.1 [EXAMS p202], [EXAMS p208].

## P17 Knapsack neighbourhoods

*MAP 2, six papers, 1.5–2 points, a written list.*

**Looks like:** a knapsack instance (values, weights, capacity), a neighbourhood described in words ("adding one item", "removing one item or adding one item", "removing one item and adding a different one"), and "indicate all neighbours of solution $(1, 0, 0, 1, 0)$". In 2025: "is it a local optimum? Justify".

**Attack:**
1. Name the neighbourhood: add one, remove or add, or swap ([[l16-heuristics-and-metaheuristics#3. Neighbourhoods: which solutions are next door|Chapter 16 §3]]).
2. Generate every move systematically, item by item.
3. Compute each candidate's weight and cross out the overweight ones.
4. Answer with the solution itself first, then the feasible neighbours (the course's convention).
5. Local optimum: compare its value with every feasible neighbour's ([[l16-heuristics-and-metaheuristics#4. Local search and local optima|Chapter 16 §4]]).

**Traps:**
- Mixing up the neighbourhoods: swap keeps the number of items fixed; remove-or-add changes it by exactly one.
- Forgetting the capacity check after the move.
- Both 2025 papers used the same six items (values 4, 5, 10, 2, 6, 3; weights 4, 4, 3, 6, 2, 1), with capacity 12 in October and 9 in the re-do [EXAMS p288], [EXAMS p300].

**Past questions:**
- [[map2-redo-2025-11-05#Q9|2025 MAP 2 re-do Q9]]: swap neighbourhood [EXAMS p300]
- [[map2-2025-10-20#Q9|2025 MAP 2 Q9]]: add-one neighbourhood, and is it a local optimum? [EXAMS p288]
- [[map2-redo-2024-11-06#III.3|2024 MAP 2 re-do III.3]]: swap neighbourhood [EXAMS p276]
- [[map2-redo-2023-11-06#III.2|2023 MAP 2 re-do III.2]]: add-one neighbourhood [EXAMS p255]
- [[map2-2023-10-25#III.1|2023 MAP 2 III.1]]: remove-or-add neighbourhood [EXAMS p250]
- [[map2-redo-2022-11-14#IV.1|2022 MAP 2 re-do IV.1]]: swap neighbourhood [EXAMS p235]

## P18 Heuristic concepts and nearest neighbour

*MAP 2, six papers, 1.5–2 points.*

**Looks like:** a cost matrix and "the nearest-neighbour tour from location 2 is" (four tours); or statements: what a constructive heuristic is; constructive against improvement against metaheuristic; metaheuristics against exact methods; intensification against diversification; "taking two parents and swapping parts of them is called…".

**Attack:**
1. **Nearest neighbour:** from the start, go to the cheapest unvisited city, reading the matrix by *rows*; return to the start at the end ([[l16-heuristics-and-metaheuristics#2. Building a solution from scratch: constructive heuristics|Chapter 16 §2]]).
2. **Definitions:** a heuristic gives a feasible solution fast with no optimality guarantee; constructive builds from scratch, improvement changes an existing solution ([[l16-heuristics-and-metaheuristics#1. Why heuristics: good answers in reasonable time|Chapter 16 §1]]).
3. **Metaheuristics:** strategies that steer local search out of local optima, balancing intensification (search a promising area) and diversification (explore new areas) ([[l16-heuristics-and-metaheuristics#5. Escaping local optima: metaheuristics|Chapter 16 §5]]).
4. **Genetic algorithms:** crossover combines two parents, mutation changes one ([[l16-heuristics-and-metaheuristics#8. Genetic algorithms|Chapter 16 §8]]).

**Traps:**
- The matrix isn't symmetric: going 1 → 5 costs a different amount from 5 → 1 [EXAMS p254].
- "Finds an optimal solution" is never right for a heuristic; "finds a feasible solution from scratch" defines a constructive one [EXAMS p250].
- Intensification and diversification are swapped in half the options [EXAMS p255].

**Past questions:**
- [[map2-redo-2025-11-05#Q8|2025 MAP 2 re-do Q8]]: constructive, improvement and metaheuristic statements [EXAMS p299]
- [[map2-2025-10-20#Q8|2025 MAP 2 Q8]]: nearest-neighbour tour from location 2 [EXAMS p287]
- [[map2-redo-2024-11-06#III.4|2024 MAP 2 re-do III.4]]: metaheuristics compared with exact methods [EXAMS p276]
- [[map2-redo-2023-11-06#III.1|2023 MAP 2 re-do III.1]]: nearest-neighbour tour from city 1 [EXAMS p254]; [[map2-redo-2023-11-06#III.3|III.3]]: diversification and intensification [EXAMS p255]
- [[map2-2023-10-25#III.2|2023 MAP 2 III.2]]: what a constructive heuristic is [EXAMS p250]
- [[map2-redo-2022-11-14#IV.2|2022 MAP 2 re-do IV.2]]: what crossover is [EXAMS p235]
- Also: simulated annealing, tabu search and Gray code statements in the November 2021 exam ([[final-2021-11-25#V.1|V.1]], [[final-2021-11-25#V.2|V.2]]) [EXAMS p191], [EXAMS p203]; genetic algorithms and Gray code in the February 2022 exam ([[final-2022-02-23#V.1|V.1]], [[final-2022-02-23#V.2|V.2]]) [EXAMS p209].

## Retired since 2022

These filled the 2012–2020 open-question papers but haven't appeared in any of the sixteen MAPs. The chapters teach them briefly; don't drill them for the re-dos.

### R1 Gomory cut from a tableau

An optimal tableau with a fractional row: derive the Gomory cut, draw it in $(x_1, x_2)$, add it and re-optimise with the dual simplex, 4–7 points. Twelve times from 2012 to 2020, never in a MAP. Taught in [[l11-cutting-planes-and-preprocessing#3. Gomory cuts: a cut from one tableau row|Chapter 11 §3]], [[l11-cutting-planes-and-preprocessing#5. The old exam question: cut, draw, re-optimise|§5]] and [[l06-dual-simplex-and-reoptimisation#6. Re-optimising after a Gomory cut|Chapter 6 §6]].

**Past questions:** 2012 1st partial 3.1 [EXAMS p5]; 2013 1st partial 3.1 [EXAMS p36–37]; January 2014 re-do 3.1 [EXAMS p51]; 2014 1st partial 3.1 [EXAMS p63]; January 2015 re-do 3.1 [EXAMS p76]; the 2015–2020 partials and re-dos (scanned) [EXAMS p89–180].

### R2 Preprocessing 0-1 problems

"What follows if $x_1 = 1$?", then the implied valid inequalities, 2 points. Five papers from 2012 to 2018. Taught in [[l11-cutting-planes-and-preprocessing#7. Preprocessing 0-1 problems|Chapter 11 §7]].

**Past questions:** 2012 1st partial 3.2 [EXAMS p7]; 2013 1st partial 3.2 [EXAMS p38]; 2014 1st partial 3.2 [EXAMS p65]; January 2015 re-do 3.2 [EXAMS p78]; January 2018 re-do 3 [EXAMS p154].

### R3 Network-simplex and transportation iterations

"Is this min-cost flow optimal? If not, do one iteration" by the network simplex (potentials, reduced costs, cycle, $\Delta$) or the negative-cycle algorithm, 3–5 points; full Dantzig iterations for transportation and full Hungarian runs. Last asked in 2016 (network simplex, negative cycles, Hungarian) and 2017 (transportation); the MAPs keep only the one-line versions in P12 and P13. Taught in [[l12-network-flows#6. The network simplex method|Chapter 12 §6]], [[l14-transportation-assignment-mst#2. Dantzig's method: multipliers, reduced costs and one cycle|Chapter 14 §2]] and [[l14-transportation-assignment-mst#4. The negative-cycle algorithm: improve any flow by re-routing|§4]].

**Past questions:** 2012 1st partial 4.1 [EXAMS p8]; 2013 1st partial 4.1 [EXAMS p39]; January 2014 re-do 4.1 [EXAMS p52]; January 2014 re-do (2nd) 2.2, transportation [EXAMS p55]; 2014 1st partial 4.1 [EXAMS p66]; the transportation and negative-cycle questions of 2013–2017 in [[l14-transportation-assignment-mst#Practice|Chapter 14's practice list]].

### R4 Bi-objective simplex and efficient sets

Full bi-objective simplex or bi-objective network-simplex runs, efficient sets of small bi-objective LPs and ILPs drawn by hand, and all efficient paths by multi-criteria labelling, 3–7 points. The graphical ones last appeared in 2020; since then only the one-line rules survive (P16). Taught in [[l15-multi-objective-optimisation#4. The bi-objective simplex method|Chapter 15 §4]], [[l15-multi-objective-optimisation#5. The bi-objective network simplex, briefly|§5]] and [[l15-multi-objective-optimisation#11. Bi-objective shortest paths, briefly|§11]].

**Past questions:** 2012 2nd partial 3.1 [EXAMS p13]; 2013 final B3.1–B3.2 [EXAMS p27–28]; 2013 2nd partial 3.1 [EXAMS p45]; the 2014–2020 second partials and re-dos (scanned), listed in [[l15-multi-objective-optimisation#Practice|Chapter 15's practice list]].

### R5 Essays and CPLEX questions

Explain achievement functions (meaning, linearisation, two properties), compare weighted sums with the ε-constraint method, outline simulated annealing or tabu search for a knapsack, or describe how to enter and solve a model in CPLEX. Common from 2012 to 2020, now reduced to statement questions inside P15 and P18. Taught in [[l15-multi-objective-optimisation#9. Achievement functions: aim at a reference point|Chapter 15 §9]], [[l16-heuristics-and-metaheuristics#6. Simulated annealing|Chapter 16 §6–8]] and, for the project, [[l02-lp-models-and-graphical-method#9. Solving an LP with CPLEX|Chapter 2 §9]].

**Past questions:** 2012 2nd partial 3.2 and 4.1 [EXAMS p14–16]; 2013 2nd partial 3.2 and 4.1 [EXAMS p45–46]; the 2014–2020 papers in [[l15-multi-objective-optimisation#Practice|Chapter 15's]] and [[l16-heuristics-and-metaheuristics#Practice|Chapter 16's]] practice lists.

## General MAP technique (Claude)

These are Claude's suggestions, built on the rules printed on the papers.

- **Time.** 30 minutes for 20 points is 90 seconds per point: 3 minutes for a 2-point item, about 7 for a 4.5-point modelling group. Do a first pass in order, answering what you can in a minute and marking the rest; then spend what's left on the computations (labels, flows, tree nodes).
- **The cover table.** In 2025, multiple-choice answers count only if copied into the table on the first page, and side calculations are ignored [EXAMS p284]. Copy each letter as you go, not at the end.
- **When to leave a box blank.** A wrong answer costs points, but only within its group, and a group never goes below 0 [EXAMS p284]. The size of the deduction isn't printed (the paper's example uses −0.75), so assume it's large. That gives three rules. A blank costs nothing. A guess in a group where you have nothing else is free, because the group can't go negative. A guess in a group where you've already earned points puts them at risk: guess there only if you've ruled out at least two of the four options.
- **More than one correct letter.** The 2022–2023 papers say to mark all correct answers [EXAMS p213], the 2024 papers that some questions have several [EXAMS p267], and the 2025 keys include pairs such as A and C [EXAMS p283], [EXAMS p295]. How partly right answers are scored isn't stated. Treat each letter as a separate true/false statement and tick only those you'd bet on; "none of the above" excludes the others.
- **Written answers.** Put the result itself in the box (the constraint, the flow list, the neighbours) with one line of justification. "Justify" means a reason, not a derivation.
- **Read the sense first.** Max or min decides the branch-and-bound bounds, the dominance direction and the cone's signs, and the papers switch between them.
- **Compute, don't remember.** The same instances come back with new numbers or flipped signs, and the answer changes with them.
