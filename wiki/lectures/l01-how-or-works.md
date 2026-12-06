---
title: "Chapter 1 · How OR works and how this course is graded"
type: lecture
chapter: 1
sources: [W12, W34, W78, PLAN, PROJ, EXAMS]
map: none
tier: must
hours: 1
topics: []
tags: [lecture, introduction, course-admin]
updated: 2026-11-29
---

> [!abstract] In this chapter
> What operations research is, the three parts of every model, and the standard problem types. Then the practical part: grading, what a MAP (the course's 30-minute test) looks like, the key dates, and how to use this wiki on the way to the re-dos on 27 January 2027. The grading part is a must. Time: about 1 hour.

## What you'll be able to do

- Name the decision variables, constraints and objective of a word problem, as the first MAP 1 question does.
- Say which standard problem type a story belongs to.
- Work out the MAP average you need for a given project grade.
- Explain how a MAP is marked and what you may bring.
- Plan your route through the chapters.

## 1. What operations research is

Every organisation makes decisions with limited means: how much of each product to make, where to put Wi-Fi antennas on a budget, in which order a courier visits its customers. **Operations research** (OR) is the field that helps with such decisions. It describes the decision as a mathematical model, solves the model, and turns the answer into advice.

INFORMS, the American OR society, calls it "the science of better". The course's own definition stresses the person: OR offers analytical tools that help decision makers build their decision-making process. The model supports the decision; it doesn't make it.

This course focuses on optimisation models in which some decisions must be whole numbers, with one objective or several. When exact methods get too slow, it turns to metaheuristics: search methods that find good, but not guaranteed best, solutions. Its seven main topics map onto this wiki like this:

| Course topic | What it means (Claude's gloss) | Chapters |
|---|---|---|
| Introduction | What OR is and how the course runs | 1 |
| Modelling | Turning a word problem into equations | 2, 7, 8 |
| Linear programming extensions | Solving linear models and reading their answers | 2–6 |
| Mixed integer linear programming | Models with whole-number decisions, and how to solve them | 7, 10, 11 |
| Combinatorial optimisation | Picking the best of a finite but huge set of options: subsets, orders, paths | 9, 12–14 |
| Multi-objective programming | Several goals at once | 15 |
| Metaheuristics | Good solutions fast when exact methods are too slow | 16 |

### A prerequisite you didn't take

IST students arrive with an undergraduate OR course behind them: linear programming (graphical and simplex methods, duality, sensitivity analysis), project management, forecasting and simulation. Chapters 2–6 teach its linear-programming part from scratch. The rest isn't used here (Claude: none of it appears in the 2025 MAPs).

> [!question]- Check yourself: the course is about *integer* programs, so why spend five chapters on *linear* programs?
> Because the main exact method for integer programs, branch-and-bound ([[l10-branch-and-bound|Chapter 10]]), solves a linear program at every step: the same model without the whole-number requirement, re-optimised with a variant of the simplex method. IST students know that part already.

**How the MAP asks this:** it doesn't. No 2025 MAP question asks what OR is.

*Sources: [W12 p11–13, p45], [W78 p10, p24–25]*

## 2. From a messy situation to a recommendation

Real decisions don't arrive as equations. A manager says "our deliveries cost too much", and someone must work out what can be decided and what limits the options. The whole path from such a worry to usable advice is the **decision-making process**.

The person or group who owns the decision is the **decision maker** (DM). Analysts build the model, but the decision maker has the final word. The process has four parts:

1. **Context:** who decides, who else is affected, what they care about, which resources exist.
2. **Problem description:** the points of view, the options, the kind of result wanted.
3. **Formal model:** the allowed solutions, the criteria for judging them, uncertainty, robustness checks.
4. **Recommendations:** advice the decision maker can act on.

The numbered list is a simplification: you loop back whenever a result shows the problem was misunderstood, and decision maker and analyst build the model together. Structuring the situation before any maths, parts 1 and 2, is called **Soft OR**.

### The formal model, step by step

In this course the formal model becomes a mixed integer linear program (section 3 explains the name), solved with the solver software CPLEX. Preprocessing simplifies the model before the solver runs (Chapter 11). The dashed arrow is Claude's addition, drawing in the loop back.

```mermaid
flowchart TD
  A["Context and problem description (Soft OR)"] --> B["Mathematical model: variables, constraints, objectives"]
  B --> C["Write it as a MILP; pick one if several fit"]
  C --> D["Preprocess, then solve with CPLEX"]
  D --> E["Analyse results; test robustness and sensitivity"]
  E --> F["Recommendations"]
  E -.->|"results look wrong"| A
```

The MAPs test the middle boxes: building models (Chapters 2, 7, 8) and how a solver works inside (Chapters 3–6, 9–11). Your group project runs through the whole chain; a project section of this wiki is planned.

**What just happened.** OR is a process, not a formula, and the MAPs test the model at its centre.

> [!question]- Check yourself: CPLEX returns an optimal plan. What's left before you're done?
> Check the results make sense, test whether the plan survives small changes in the data (robustness and sensitivity), and turn it into recommendations. If something looks wrong, loop back and fix the model.

**How the MAP asks this:** not directly. The process matters for the project report.

*Sources: [W12 p46–48], [W34 p8], [PROJ p2]*

## 3. The three parts of every model

Here's a story modelled on the first question of the 2025 MAP 1 re-do. A town of four blocks wants public Wi-Fi, with three candidate hotspot sites (Claude's example):

| Site | Cost (thousand €) | Blocks covered |
|---|---|---|
| A | 5 | 1, 2, 3 |
| B | 4 | 2, 4 |
| C | 3 | 3, 4 |

Which sites should the town choose so that every block is covered, at the lowest total cost?

Start by asking what must be found: *which sites get a hotspot*. Those unknowns are the **decision variables**, the numbers the model chooses. Here there's one per site, $y_A$, $y_B$ and $y_C$, each equal to 1 if the site gets a hotspot and 0 if not.

A variable that can only be 0 or 1 is a **binary variable**: it encodes a yes/no decision. Almost every model in this course uses them.

The costs and the coverage are fixed facts the town can't change. They're the model's **parameters** (the course also says "givens"). Keeping data apart from decisions is the first habit of good modelling.

Each block must be covered by at least one chosen site. Block 1 is covered only by A, so $y_A \ge 1$; block 2 by A or B, so $y_A + y_B \ge 1$; and so on. Each such rule is a **constraint**: a condition every acceptable solution must meet. Together, the constraints mark out the **feasible region**: all the choices that satisfy every constraint.

Last comes the goal. The total cost is $5y_A + 4y_B + 3y_C$, because a site's cost counts only when its variable is 1. The quantity you minimise or maximise is the **objective function**. Put together:

$$
\begin{aligned}
\min\ & 5y_A + 4y_B + 3y_C \\
\text{subject to } & y_A \ge 1 && \text{(block 1)}\\
& y_A + y_B \ge 1 && \text{(block 2)}\\
& y_A + y_C \ge 1 && \text{(block 3)}\\
& y_B + y_C \ge 1 && \text{(block 4)}\\
& y_A,\ y_B,\ y_C \in \{0, 1\}.
\end{aligned}
$$

### Solving it by listing every option

With three sites there are only $2^3 = 8$ choices, so check them all:

| Sites chosen | Cost | Blocks covered | Feasible? |
|---|---|---|---|
| none | 0 | none | no |
| A | 5 | 1, 2, 3 | no: block 4 uncovered |
| B | 4 | 2, 4 | no |
| C | 3 | 3, 4 | no |
| A, B | 5 + 4 = 9 | all | yes |
| A, C | 5 + 3 = 8 | all | yes ← cheapest |
| B, C | 4 + 3 = 7 | 2, 3, 4 | no: block 1 uncovered |
| A, B, C | 12 | all | yes |

The cheapest feasible choice is A and C, for 8 thousand euros. You can also reason it out: block 1 forces A in, block 4 then needs B or C, and C is cheaper.

Listing doesn't scale, though: 30 sites give $2^{30}$ choices, over a billion. That's the exponential growth you know from TDT4120, and it's why the course teaches smarter methods (Chapters 9–11).

### The general form, and the name MILP

For any town, write $c_j$ for the cost of site $j$, and let the parameter $a_{ij}$ be 1 if site $j$ covers block $i$ (0 otherwise):

$$\min \sum_j c_j y_j \quad \text{subject to} \quad \sum_j a_{ij} y_j \ge 1 \ \text{ for every block } i, \qquad y_j \in \{0, 1\}.$$

In words: pay for the sites you open, and make sure every block sees at least one open site that covers it. The factor $a_{ij}$ switches off the sites that don't cover block $i$.

Every term is a number times one variable, so the model is *linear* ([[l03-simplex-method#1. What a linear program is|Chapter 3]] says more). A model with a linear objective, linear constraints and some integer variables is a **mixed integer linear program**, or MILP; "mixed" because other variables may take fractional values. This one, with only binary variables, is the special case the course calls a binary integer linear program.

**What just happened.** Decision variables say what you choose, constraints what you must respect, and the objective how you score a choice. The common slip is turning data into a variable: the coverage $a_{ij}$ is known in advance, so it's a parameter.

> [!question] Check yourself: two questions from the 2025 MAP 1 re-do
> The paper gives the general Wi-Fi problem: blocks $i \in I$, sites $j \in J$, costs $c_j$, and $a_{ij} = 1$ if site $j$ covers block $i$. Cover every block at least once, at minimum cost.
>
> **Part (a), 1.5 points.** Which decision variables? (a) Binary $y_j$: hotspot at site $j$? (b) Binary $x_{ij}$: block $i$ served by site $j$? (c) Integer $y_j \ge 0$: blocks served by site $j$. (d) Integer $x_{ij} \ge 0$: times site $j$ serves block $i$.
>
> **Part (b), 1.5 points.** Which constraints guarantee every block is covered? (a) $\sum_{j \in J} a_{ij} y_j \ge 1$ for all $i \in I$. (b) The same sum $= 1$ for all $i$. (c) $\sum_{i \in I} a_{ij} y_i \ge 1$ for all $j \in J$. (d) That sum $= 1$ for all $j$.

> [!success]- Answer (Claude-written; it agrees with the letters handwritten in the paper's answer grid)
>
> *Source: [EXAMS p289–290]*
>
> **Part (a): option (a).** The cost depends only on which sites are open, and coverage is known data. You'd need $x_{ij}$ only if each block had to be assigned to one particular site. Options (c) and (d) count things that aren't choices.
>
> **Part (b): option (a).** These are the small example's block constraints. Option (b) forbids overlaps, which is impossible in the small example: A must be open, and both B and C overlap with it. Options (c) and (d) sum over blocks, and $y_i$, a site variable indexed by a block, makes no sense.

**How the MAP asks this:** exactly like that, in a modelling group worth 8 of the paper's 20 points [EXAMS p290–291]. Chapters 7 and 8 teach the rest.

*Sources: [W12 p48], [W34 p6–7, p10, p12], [W78 p6]*

## 4. Standard problem types

Most real problems are variations on a dozen well-studied ones. Recognise the type and you get a ready-made model to start from. Here's the course's rough taxonomy; the last column is this wiki's:

| Problem type | Typical question | Standard models | Taught in |
|---|---|---|---|
| Location | Where should the antennas go? | Set cover, facility location | [[l07-building-milp-models\|Chapter 7]] |
| Covering and partitioning | How do we split a set into groups? | Set cover, cluster sum, job assignment | [[l07-building-milp-models\|Chapter 7]] |
| Network design | Which network connects everything at least cost? | Spanning tree | [[l07-building-milp-models\|Chapters 7]], 14 |
| Routing | What's the best round trip? | Travelling salesperson | [[l07-building-milp-models\|Chapters 7]], 16 |
| Assignment | Which worker goes to which machine? | Job assignment | [[l07-building-milp-models\|Chapters 7]], 14 |
| Allocation | How do we share resources among projects? | Knapsack, job assignment | [[l07-building-milp-models\|Chapters 7]], [[l09-knapsack-and-dynamic-programming\|9]] |
| Sequencing | In what order should tasks run? | Travelling salesperson, job sequencing | [[l07-building-milp-models\|Chapter 7]] |
| Scheduling | How should tasks be arranged over time? | Job sequencing | [[l07-building-milp-models\|Chapter 7]] |

The Wi-Fi problem of section 3 is a location problem, modelled as a set cover: the cheapest collection of sites that covers every block.

Job assignment appears in three rows: one model can answer several questions. So treat the table as starting points, not a strict classification.

> [!question]- Check yourself: name the type and a standard model
> 1. A courier must visit 12 customers and return to the depot, driving as little as possible.
> 2. A firm has a budget of 1 million euros and eight candidate projects, each with a cost and an expected return.
> 3. Six villages must be linked by fibre cable, using as little cable as possible.
>
> *Answers:* 1 is routing (travelling salesperson). 2 is allocation (knapsack: each project is in or out, and the costs must fit the budget). 3 is network design (minimum spanning tree).

**How the MAP asks this:** never as a definition, but the 2025 papers used a set cover, five knapsack questions, a spanning tree, a travelling salesperson tour and an assignment.

*Sources: [W12 p49], [EXAMS p283–300]*

## 5. How you're graded

- The group project counts 50%, with a minimum of 7.5.
- The two MAPs count 50%, and their average must be at least 7.5 (the rule sets no minimum per MAP).
- The overall average must be at least 9.5.

Grades run from 0 to 20, the Portuguese scale, where 9.5 is a pass (Claude). Each MAP has 20 points.

### What MAP average do you need?

Write $P$ for your project grade and $M$ for your MAP average, both out of 20. The overall grade $\tfrac12 P + \tfrac12 M$ must reach 9.5:

$$\tfrac12 P + \tfrac12 M \ge 9.5 \iff P + M \ge 19 \iff M \ge 19 - P.$$

So project grade plus MAP average must reach 19, and $M$ must also reach 7.5 on its own: you need the larger of 7.5 and $19 - P$ (Claude's example):

| Project grade $P$ | $19 - P$ | MAP average you need |
|---|---|---|
| 14 | 5 | 7.5 (the minimum decides) |
| 11.5 | 7.5 | 7.5 |
| 10 | 9 | 9 |
| 8 | 11 | 11 |
| 7 | 12 | none is enough: the project is below its minimum of 7.5 |

An average of 7.5 means 15 of the 40 MAP points, for example 8 and 7. The sources don't say how grades are rounded.

> [!warning] Unknowns about the re-dos
> The plan gives only the date, 27 January 2027 (time to be announced). It doesn't say whether both MAPs can be re-done that day or whether a re-do grade replaces the original. This page assumes your two re-do grades are your MAP grades; ask the lecturers (see [[gaps]]).

### What a MAP looks like

The three 2025 papers in the compilation all follow the same format:

- **30 minutes, 20 points.** The questions come in topic groups with their own points: MAP 1 had modelling (8) and solving (12); MAP 2 had network flows (8.5), multi-objective optimisation (7.5) and heuristics (4).
- **Mostly multiple choice.** Each paper had 7 or 8 multiple-choice questions worth 14 points and 3 short written answers worth 6 (counted from the cover grids). Some ask "which statements are correct?", where several options can be right.
- **Answers go in the grid on the cover.** Multiple-choice answers not copied there aren't marked, and side calculations don't count.
- **Negative marking per group.** Questions "can have nonsense answers" that cost points. The deduction counts only within its group, and a group can't go below 0. The paper's own example: 0.5 and −0.75 in a two-question group gives 0, not −0.25.

> [!tip] Claude's take: when to guess
> A group can't drop below 0, so guessing in a group where you know nothing is close to free. In a group where you've earned points, a wrong guess can eat into them. The papers don't say which wrong options count as "nonsense" or what they cost, so guess where you're lost and be careful where you're doing well.

### What you may bring

Pencils, sharpener and eraser; pens in any colour except red; a geometry set (the ruler helps with graphical questions); a basic scientific calculator, with no graphing or memory functions. No phones or smartwatches. Arrive 15 minutes early and write every answer in the stapled booklet: extra sheets aren't marked.

> [!question]- Check yourself: your project gets 9. What MAP average do you need, and how many MAP points is that?
> $19 - 9 = 10$, above the 7.5 minimum, so you need an average of 10: 20 of the 40 points, for example 11 and 9.

**Where this matters:** only the average counts, so a strong MAP 1 can make up for a weak MAP 2, or the other way round.

*Sources: [W12 p16–19], [EXAMS p283–284, p289–290, p295–296]*

## 6. The calendar and the key dates

The course runs over 14 weeks, from 7 September to 18 December 2026, with two lectures of 1.5 hours a week. Here's the plan, with the chapters that cover each block:

| Weeks | Dates (2026) | Topics | Chapters |
|---|---|---|---|
| 1–2 | 7–18 Sep | Introduction, CPLEX, project rules; modelling exercises; standard models; start of the LP review | 1, 2, 7 |
| 3–4 | 21 Sep–2 Oct | LP review and economic interpretation; non-linear conditions in constraints and objectives | 2–6, 8 |
| 5–6 | 5–16 Oct | Working with CPLEX; set covering, facility location, clustering, job sequencing, more combinatorial problems | 7, 9 |
| 7–8 | 19 Oct–6 Nov | Satisfiability; branch-and-bound; cutting planes; branch-and-cut; preprocessing. MAP 1 on 2 Nov, 10:00 | 7, 10, 11 |
| 9–10 | 9–20 Nov | Network flows: minimum-cost flow, network simplex, maximum flow, shortest paths; transportation, assignment, spanning trees | 12–14 |
| 11–12 | 23 Nov–4 Dec | Multi-objective optimisation | 15 |
| 13–14 | 7–18 Dec | Metaheuristics and local search; simulated annealing, tabu search, genetic algorithms. MAP 2 on 17 Dec, 10:00 | 16 |

Judging by the plan, MAP 1 covers weeks 1–8 and MAP 2 weeks 9–14, which matches the split in the 2025 papers (Claude). The dates that matter for you:

| Date | What |
|---|---|
| 18 Dec 2026, 23:59 | Project report due, uploaded on Fénix |
| 4–5 Jan 2027 | Project presentations; they may consist only of questions about your project |
| 27 Jan 2027, time TBA | MAP re-dos |

The earlier project deadlines (groups of exactly four by 18 September, a ten-line topic description by 2 October) have passed.

Don't read the old papers' dates as a pattern. Their covers say the 2025/26 course ran in the "1st Period", and its MAP 2 fell on 20 October and both re-dos on 5 November [EXAMS p283, p289, p295].

*Sources: [PLAN p1–3], [PROJ p1], [W12 p8]*

## 7. How to use this wiki

Read the chapters in order, try each folded check question before opening it, and finish with the Practice section. Revision cards and past-paper pages will follow. Where each 2025 MAP group is taught, which is also a map of the points:

| Paper and group (points) | What was asked | Chapters |
|---|---|---|
| MAP 1 re-do: modelling (8) | Wi-Fi set cover: variables, constraints, one constraint to write; linearise a product of three binaries; choose a big-M value | 7, 8 |
| MAP 1 re-do: solving (12) | Can the simplex method start; knapsack by dynamic programming; an LP relaxation read from a graph; a valid inequality; branch-and-bound subproblems | 2–4, 9–11 |
| MAP 2 and re-do: network flows (8.5) | Shortest-path labels; maximum flow and minimum cut; making a flow feasible; spanning-tree or assignment cost | 12–14 |
| MAP 2 and re-do: multi-objective (7.5) | Dominance; weighted sums; ε-constraint; achievement function; bi-objective knapsack labels | 15 |
| MAP 2 and re-do: heuristics (4) | Nearest neighbour for the travelling salesperson; true or false on heuristics; a knapsack neighbourhood and local optimum | 16 |

A suggested order (Claude's), where an arrow means "read this first". Chapters 2–11 are for MAP 1 and 12–16 for MAP 2:

```mermaid
flowchart LR
  LP["Ch 2–6: linear programming"] --> MOD["Ch 7–8: building MILP models"]
  MOD --> DP["Ch 9: knapsack by DP"]
  LP --> BB["Ch 10–11: branch-and-bound, cuts"]
  DP --> BB
  LP --> NET["Ch 12–14: network flows"]
  LP --> MO["Ch 15: multi-objective"]
  DP --> MO
  DP --> HEU["Ch 16: heuristics"]
```

> [!tip] Claude's take: a route for the time you have
> Read Chapters 2–6 carefully first: MAP 1's 12-point solving group rests on them, and so does the network simplex. If the project needs you before Christmas, read the modelling Chapters 7 and 8 early. In MAP 2, [[l15-multi-objective-optimisation|Chapter 15]] alone carried 7.5 of 20 points in 2025. Keep the last week before 27 January for timed past papers.

"Claude's take", "Claude's example" and "(Claude)" mark material from Claude rather than the course. For a second explanation, the main textbook is Hillier and Lieberman, *Introduction to Operations Research*, 8th edition.

*Sources: [EXAMS p283–300], [W12 p20]*

## Key takeaways

- OR turns a decision into a model, solves it, and turns the answer into advice for a decision maker.
- Every model has decision variables, constraints and one or more objectives, built on fixed parameters.
- This course is about MILPs, and most of its problems are variations of a few standard types.
- MAP average needed = the larger of 7.5 and 19 minus your project grade (project ≥ 7.5 too).
- A MAP: 30 minutes, 20 points, mostly multiple choice, answers in the cover grid, negative marking floored at 0 per group.
- Key dates: project 18 Dec 2026, presentations 4–5 Jan 2027, re-dos 27 Jan 2027.

## Words to know

| Term | Meaning |
|---|---|
| operations research | The field that turns decisions into mathematical models, solves them and turns the answers into advice (OR for short) |
| decision-making process | The whole path from a vague problem to advice: context, problem description, formal model, recommendations |
| decision maker | The person or group who owns the decision (DM); the model supports them |
| Soft OR | Methods for structuring a messy situation before any maths is written |
| decision variables | The unknowns the model chooses, such as $y_j$ = 1 if site $j$ gets a hotspot |
| binary variable | A variable that can only be 0 or 1; it encodes a yes/no decision |
| parameters | Fixed data the decision maker can't change, such as costs $c_j$ and coverage $a_{ij}$ (also called givens) |
| constraint | A condition every acceptable solution must meet |
| feasible region | The set of all solutions that satisfy every constraint |
| objective function | The quantity to minimise or maximise; a model can have more than one |
| mixed integer linear program | A model with a linear objective, linear constraints and some integer variables (MILP) |
| MAP | The course's name for its 30-minute in-class tests: two in the semester, plus re-dos (the sources never spell out the acronym) |

## What to skip

- **OR's history, nature, impact, application fields, place at IST and careers.** Interesting background, never examined.
- **Course admin you don't need:** timetable, office hours, contacts, links.
- **The theory of problems and systems:** givens, operations, "find problems", systems theory. Keep only the question "what must be found?"; Chapter 7 turns it into a recipe.
- **Soft OR methods.** Named but not taught, and never asked.

## Practice

- The check questions in sections 3–5, especially the two 2025 MAP 1 re-do questions in section 3 (the whole paper: [[map1-redo-2025-11-05|MAP 1 re-do, November 2025]]).
- Section 2's four parts were a 1.5-point MAP question in the November 2022 re-do ([[map1-redo-2022-11-14#Q3|its page]]).
- The real practice starts in Chapter 2. Once the past-paper pages exist, sit a full 30-minute MAP after each MAP's chapters.

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. What OR is | W12 p11–13, p45 · W78 p10, p24–25 |
| 2. The decision-making process | W12 p46–48 · W34 p8 · PROJ p2 |
| 3. The three parts of every model | W12 p48 · W34 p6–7, p10, p12 · W78 p6 · EXAMS p289–291 |
| 4. Standard problem types | W12 p49 · EXAMS p283–300 |
| 5. How you're graded | W12 p16–19 · EXAMS p283–284, p289–290, p295–296 |
| 6. Calendar and key dates | PLAN p1–3 · PROJ p1 · W12 p8 · EXAMS p283, p289, p295 |
| 7. How to use this wiki | EXAMS p283–300 · W12 p20 |
| Left for Chapter 7 | W34 p11, p13–16 |
| Skipped (see What to skip) | W12 p4–7, p9–10, p14–15, p21–42 · W34 p3–5, p9 |
