---
title: "Chapter 7 · Building a MILP model"
type: lecture
chapter: 7
sources: [W34, W12, W56, W78, CPX, CPXN, MILPN, RES, WOOD, EXAMS, PROJ]
map: 1
tier: must
hours: 3
topics: []
tags: [lecture, integer-programming, modelling]
updated: 2026-12-05
---

> [!abstract] In this chapter
> A fixed recipe for turning a story into a mixed integer linear program, then the standard models the MAPs reuse: Sudoku-style puzzles, knapsacks, facility location, lot-sizing, the travelling salesperson, scheduling and cutting stock. All eight MAP 1s since 2022 open with a three-part modelling story worth 4.5–5 points. MAP 1. Time: about 3 hours.

## Before you start

- **[[l01-how-or-works#3. The three parts of every model|Chapter 1, section 3]]:** decision variables, binary variables, constraints, the objective and the name MILP, via the Wi-Fi set cover. This chapter builds on them.
- **[[l02-lp-models-and-graphical-method#2. Writing the model once: sets, indices and parameters|Chapter 2, sections 1–2]]:** writing a model with sets, indices, parameters and "for every $i$" tags, as every model here is.

## What you'll be able to do

- Build a MILP from a short story with a fixed six-step recipe.
- In a MAP modelling group, pick the right variables and constraint, and write the objective, for knapsack, location, lot-sizing, routing, scheduling and cutting-stock stories.
- Decide whether "any objective function can be considered" is true for a problem.
- Recognise the course's other standard models from their story.

## 1. A recipe for any model

In Chapter 2 the variables were obvious: how many doors, how many windows. In integer models the right variables are often *not* the quantities the story mentions, so the course gives you a way of finding them.

An **activity** is something the system does that you can decide about: producing, cutting a plank, filling a Sudoku cell. Find the main activity, then ask what must be found about it. The answer is your decision variable:

| Story | Main activity | What must be found | Decision variable |
|---|---|---|---|
| Wyndor, CorkMaxPro (Chapter 2) | Producing | How much of each product | $x_j \ge 0$: amount of product $j$ |
| Sudoku (section 2) | Filling cells | Which number goes in each cell | $x_{ijk}$ binary |
| Grilling planks (section 8) | Cutting planks | How many planks are cut with each cutting pattern | $x_j$ integer |
| Merchant of Baghdad (section 2) | Giving barrels to sons | How many barrels of each type each son gets | $x_{ij}$ integer |
| Peterson & Johnson (Practice) | Carrying out projects | Which projects to do | $x_j$ binary |

The facts in a story come in two kinds. **Intra-activity information** concerns one activity on its own, such as "each course gets 1 to 4 study days". **Inter-activity information** links activities, such as "all the study days add up to at most 7". Each kind usually becomes its own family of constraints, and either may be only implied by the story.

### The recipe

1. **Activity.** Name the main activity and what must be found about it.
2. **Sets and indices.** List what the model talks about: items, courses, periods, cities.
3. **Parameters.** List the given numbers, each with its indices and unit.
4. **Decision variables.** Write each one's meaning, its indices and its type (table below).
5. **Constraints.** Write the intra-activity family, then the inter-activity ones. Tag each with its "for every" index.
6. **Objective.** Or none at all, if any feasible answer will do (section 2).

| The variable… | Type | Example |
|---|---|---|
| measures an amount that can be split (litres, hours, euros) | continuous: $x \ge 0$ | quantity shipped |
| counts whole things (planks, barrels, copies) | integer: $x \ge 0$ and integer | planks cut with a pattern |
| records a yes/no decision | binary: $x \in \{0, 1\}$ | open a site or not |

The course names a model after its variable types. With only continuous variables it's an LP, and with a mix it's a MILP (Chapter 1). A model with only integer variables is a **pure integer linear program** (PILP). One with only binary variables is a **binary integer linear program** (BILP).

Each extra restriction can only shrink the feasible set. So for the same constraints, binary solutions $X_B$ sit inside integer ones $X_I$, inside mixed ones $X_M$, inside the LP's $X$: $X_B \subseteq X_I \subseteq X_M \subseteq X$. That's why the LP relaxation's optimum bounds the integer optimum ([[l10-branch-and-bound|Chapter 10]]).

### Worked example: the final exams

A student has 7 days to study for exams in four courses, giving each course 1 to 4 whole days. She expects these grade points:

| Days | Course 1 | Course 2 | Course 3 | Course 4 |
|---|---|---|---|---|
| 1 | 4 | 3 | 5 | 2 |
| 2 | 4 | 5 | 6 | 4 |
| 3 | 5 | 6 | 8 | 7 |
| 4 | 8 | 7 | 8 | 8 |

How should she split her days to earn the most points? Run the recipe:

1. **Activity:** studying a course. What must be found: how many days each course gets.
2. **Sets:** study options $i = 1, \dots, 4$ (days) and courses $j = 1, \dots, 4$.
3. **Parameters:** $c_{ij}$, the points from $i$ days on course $j$ (the table).
4. **Variables:** $x_{ij} = 1$ if course $j$ gets exactly $i$ days, 0 otherwise. Binary.
5. **Constraints.** Intra-activity: each course gets exactly one option. For course 1 that's $x_{11} + x_{21} + x_{31} + x_{41} = 1$. Inter-activity: option $i$ uses $i$ days, and the days add up to at most 7.
6. **Objective:** the points of the chosen options.

$$
\begin{aligned}
\max\ & \sum_{i=1}^{4}\sum_{j=1}^{4} c_{ij}\,x_{ij}\\
\text{subject to } & \sum_{i=1}^{4} x_{ij} = 1, && j = 1, \dots, 4 \quad \text{(one option per course)}\\
& \sum_{i=1}^{4}\sum_{j=1}^{4} i\,x_{ij} \le 7 && \text{(7 days in total)}\\
& x_{ij} \in \{0, 1\}, && i, j = 1, \dots, 4.
\end{aligned}
$$

That's the official handwritten model. The best of the 35 day-splits that fit gives courses 1–4 one, two, one and three days: $4 + 5 + 5 + 7 = 21$ points (Claude, listing all 35).

> [!tip] Claude's take: why one binary per option, not one integer per course
> An integer $d_j \in \{1, 2, 3, 4\}$, the days for course $j$, looks more natural. But course 1's points (4, 4, 5, 8) aren't proportional to its days, so no linear objective $c_j d_j$ can express them. With one binary per (option, course), any table of values becomes linear.

**What just happened.** Six steps in a fixed order turned a story into a BILP. The common slip is to forget the inter-activity constraint: without the 7-day limit, every course would get 4 days.

> [!question]- Check yourself: the World Health Council
> Five medical teams can go to three countries. Sending 0, 1, …, 5 teams adds these thousands of person-years of life: 0, 45, 70, 90, 105, 120 (country 1); 0, 20, 45, 75, 110, 150 (country 2); 0, 50, 70, 80, 100, 130 (country 3). Write the model.
>
> *Answer (the official handwritten model):* $x_{ij} = 1$ if country $j$ gets $i$ teams, for $i = 0, \dots, 5$ (a country may get none) and $j = 1, 2, 3$. Then $\sum_{i} x_{ij} = 1$ for each $j$, $\sum_i \sum_j i\,x_{ij} \le 5$, and maximise $\sum_i \sum_j c_{ij}x_{ij}$. *Claude's check:* the best split is 1, 3 and 1 teams, for $45 + 75 + 50 = 170$.

**How the MAP asks this:** in every MAP 1 since 2022, part (a) of the modelling group is about the decision variables: their meaning, indices or type. Sections 2–8 show the real questions.

*Sources: [W34 p4–16], [W78 p6–7], [W12 p95–96], [RES p3]*

## 2. Feasibility problems: when any objective works

In Sudoku, you fill a 9×9 grid, some of whose cells are given, so that every row, column and 3×3 block holds 1 to 9 once each. No valid grid is "better" than another.

A problem that asks only for *some* feasible solution is a **feasibility problem**. Every feasible solution is equally good, so any objective function can be used, even "maximise 0". The merchant of Baghdad and the $n$-queens puzzle are feasibility problems too.

The activity is filling cells. As with the final exams, the number goes into an index, not into the variable's value: $x_{ijk} = 1$ if the cell in row $i$ and column $j$ holds number $k$, and 0 otherwise.

An equation saying exactly one of a group of binaries equals 1 is an **assignment constraint**. Sudoku is four families of them, plus the clues. Write $B_\ell$ for the nine cells of block $\ell$, numbering blocks 1–9 left to right, top to bottom:

$$
\begin{aligned}
& \sum_{k=1}^{9} x_{ijk} = 1, \quad i, j = 1, \dots, 9 && \text{(one number per cell)}\\
& \sum_{j=1}^{9} x_{ijk} = 1, \quad i, k = 1, \dots, 9 && \text{(each number once per row)}\\
& \sum_{i=1}^{9} x_{ijk} = 1, \quad j, k = 1, \dots, 9 && \text{(once per column)}\\
& \sum_{(i,j) \in B_\ell} x_{ijk} = 1, \quad \ell, k = 1, \dots, 9 && \text{(once per block)}\\
& x_{ijk} = 1 \ \text{ for every clue}, \quad x_{ijk} \in \{0, 1\}.
\end{aligned}
$$

### Worked example: one constraint, and the count

Take block 1 and number 1. Block 1 is the top-left corner, $B_1 = \{(1,1), (1,2), (1,3), (2,1), (2,2), (2,3), (3,1), (3,2), (3,3)\}$, so its constraint reads

$$
x_{111} + x_{121} + x_{131} + x_{211} + x_{221} + x_{231} + x_{311} + x_{321} + x_{331} = 1.
$$

The model has $9 \times 9 \times 9 = 729$ binaries. Each family has $9 \times 9 = 81$ constraints, one per value of its two tag indices, so the four families give 324, plus one per clue.

A reading habit that catches most MAP traps: the "for every" indices plus the index you sum over must be exactly the variable's indices. In the row family you sum over $j$ and tag $i$ and $k$: that's $i, j, k$, each once.

**What just happened.** Sudoku is pure assignment constraints with no objective. The common slip is $x_{ijk} \in \{1, \dots, 9\}$: the number lives in the index $k$, and the variable only says yes or no.

> [!question] Exam-style question (October 2022 MAP 1, question 1, 4.5 points)
> Rows $i$, columns $j$ and numbers $k$ run from 1 to 9.
>
> (a) The variable $x_{ijk}$, "cell $(i, j)$ holds $k$", is defined by: (a) $x_{ijk} \ge 0$; (b) $x_{ijk} \ge 0$ and integer; (c) $x_{ijk} \in \{1, \dots, 9\}$; (d) none of these, justify.
>
> (b) Which constraints can model the assignment of numbers to cells? (a) $\sum_i \sum_j k\,x_{ijk} = 1$ for all $k$; (b) $\sum_k x_{ijk} = 1$ for all $i, j$; (c) $\sum_i x_{ijk} = 1$ for all $i, k$; (d) $\sum_i x_{ijk} = 1$ for all $j, k$.
>
> (c) "Any objective function can be considered": true or false?

> [!success]- Official answer
>
> *Source: [EXAMS p213]*
>
> **Answer:** (a) (d), with $x_{ijk} \in \{0, 1\}$; (b) (b) and (d); (c) true: only a feasible solution is wanted.
>
> *Why (Claude):* in (b), option (c) sums over $i$ but also tags $i$, which breaks the reading habit above. Option (a) multiplies by the number $k$, which makes no sense in a "how many" count.

> [!question]- Check yourself: the merchant of Baghdad
> Three sons share 21 honey barrels: 7 full, 7 half full, 7 empty. Each must get the same number of barrels and the same amount of honey, without moving honey, and at most 4 barrels of one kind. Write the model. Is it a feasibility problem?
>
> *Answer (the official handwritten model):* $x_{ij}$ = barrels of type $j$ (full, half, empty) for son $i$, integer, $x_{ij} \le 4$. Then $\sum_j x_{ij} = 7$ (barrels per son), $\sum_i x_{ij} = 7$ (barrels per type) and $x_{i1} + 0.5\,x_{i2} = 3.5$ (honey per son). Yes: any objective works. *Claude's check:* one son gets 3 full, 1 half and 3 empty barrels; the others get 2, 3 and 2.

**How the MAP asks this:** "Any objective function can be considered: true or false?" appears in three MAP 1s. It was true for Sudoku and for a contiguous-sequence problem in the 2022 re-do ([[l08-modelling-tricks|Chapter 8]]), and false for cutting stock in 2023 (section 8) [EXAMS p213, p225, p237].

*Sources: [W12 p94, p98], [W34 p14–15], [RES p2, p5]*

## 3. Knapsacks: items, capacities and copies

You're packing for a trip, and your bag holds 1,100 g. Five items are on the bed:

| Item | Watch | Gloves | Shoes | Tie | Deodorant |
|---|---|---|---|---|---|
| Weight $w_i$ (g) | 300 | 200 | 700 | 100 | 150 |
| Value $v_i$ | 10 | 6 | 13 | 4 | 1 |

Choosing a subset of items with the largest total value whose total weight fits a capacity is the **knapsack problem**. Each item is in or out, so $x_i = 1$ if item $i$ is taken. With $I$ the set of items and $C$ the capacity, the model is:

$$
\max \sum_{i \in I} v_i x_i \quad \text{subject to} \quad \sum_{i \in I} w_i x_i \le C, \qquad x_i \in \{0, 1\},\ i \in I.
$$

Here that's: maximise $10x_1 + 6x_2 + 13x_3 + 4x_4 + x_5$ subject to $300x_1 + 200x_2 + 700x_3 + 100x_4 + 150x_5 \le 1100$. The best choice is the watch, the shoes and the tie: exactly 1,100 g, value 27 (Claude, checking all 32 subsets). [[l09-knapsack-and-dynamic-programming|Chapter 9]] solves knapsacks by dynamic programming.

### The relatives

The MAPs prefer variants. A **multiple knapsack problem** has several knapsacks, each with its own capacity. A **generalised assignment problem** assigns objects to bins, where profit and weight depend on the bin. All share one shape: a capacity per container, and a limit per item.

| Model | Variables | Capacity, for every container $j$ | Limit, for every item $i$ | Objective |
|---|---|---|---|---|
| Knapsack | $x_i \in \{0, 1\}$ | $\sum_i w_i x_i \le C$ (one bag) | (built into $x_i \le 1$) | $\max \sum_i v_i x_i$ |
| Multiple knapsack, $u_i$ copies of item $i$ | $x_{ij}$ integer, $0 \le x_{ij} \le u_i$ | $\sum_i w_i x_{ij} \le B_j$ | $\sum_j x_{ij} \le u_i$ | $\max \sum_i \sum_j v_i x_{ij}$ |
| Generalised assignment | $x_{ij} \in \{0, 1\}$ | $\sum_i w_{ij} x_{ij} \le u_j$ | $\sum_j x_{ij} \le 1$ | $\max \sum_i \sum_j p_{ij} x_{ij}$ |

The "for every" index names who owns the limit, and the sum runs over whatever competes for it. Knapsack $j$'s capacity is shared by all items: "for every $j$, sum over $i$". Item $i$'s copies are shared by all knapsacks: "for every $i$, sum over $j$".

### Worked example: the November 2023 MAP 1 re-do

Items $i = 1, \dots, n$ have $u_i \ge 1$ copies each, a value $v_i$ and a weight $w_i$. Knapsacks $j = 1, \dots, m$ have capacities $B_j$. Decide how many copies of each item go in each knapsack, maximising total value [EXAMS p242].

**(a) The variables.** Options: (a) $0 \le x_{ij} \le u_i$, the copies of item $i$ in knapsack $j$; (b) the same, and integer; (c) the same, and binary; (d) none. Copies are whole, so (b). Binary would allow one copy per knapsack at most.

**(b) The capacity.** Options: (a) $\sum_i w_i x_{ij} \le B_j$ for all $j$; (b) $\sum_j w_i x_{ij} \le B_j$ for all $i$; (c) and (d), the same with $\ge$. Knapsack $j$ owns the capacity, so tag $j$ and sum over $i$: (a). Option (b) uses $B_j$ with no $j$ fixed.

**(c) The copies limit.** Why is $\sum_j x_{ij} \le u_i$ needed? The official answer: without it, each knapsack could take all $u_i$ copies, so the total used could exceed the $u_i$ that exist.

**What just happened.** Every variant is "pack things into containers": one variable per (item, container), a capacity per container, a limit per item. The usual trap is swapping the tag and the summed index.

> [!question] Exam-style question (November 2024 MAP 1 re-do, question 1, 4.5 points)
> Objects $i \in O = \{1, \dots, n\}$ go to bins $j \in B = \{1, \dots, m\}$, each object to at most one bin. Assigning object $i$ to bin $j$ earns $p_{ij}$ and adds weight $w_{ij}$ to bin $j$, whose capacity is $u_j$. Maximise the total profit.
>
> (a) The variables: (a) $x_j \ge 0$ integer, the times bin $j$ is used; (b) $x_{ij} \in \{0, 1\}$, whether object $i$ goes to bin $j$; (c) $x_{ij} \ge 0$ integer, the times object $i$ goes to bin $j$; (d) $x_{ij} \ge 0$ integer, the bins assigned to object $i$.
>
> (b) The capacity of each bin: (a) $\sum_{i=1}^{n} w_i x_{ij} \le u_j$ for all $j$; (b) $\sum_{j=1}^{m} w_j x_{ij} \le u_i$ for all $i$; (c) $\sum_{i=1}^{n} w_{ij} x_{ij} \le u_j$ for all $j$; (d) $\sum_{j=1}^{m} w_{ij} x_{ij} \le u_i$ for all $i$.
>
> (c) Write the objective function.

> [!success]- Official answer
>
> *Source: [EXAMS p262]*
>
> **Answer:** (a) (b); (b) (c); (c) $\max \sum_{i=1}^{n}\sum_{j=1}^{m} p_{ij}x_{ij}$.
>
> *Why (Claude):* an object is in a bin or not, so binary. The weight depends on the bin, $w_{ij}$, which rules out (a); (b) and (d) put the capacity on objects. The model also needs $\sum_j x_{ij} \le 1$ for every object, which wasn't asked.

**How the MAP asks this:** besides these two groups, the October 2023 MAP 1 asked you to pick the plain knapsack model [EXAMS p238].

*Sources: [CPX p2–4], [CPXN p1], [W12 p86]*

## 4. Location: open sites, then serve customers

A company may open distribution centres at locations $i \in I$ to supply stores $j \in J$. Opening centre $i$ costs a fixed $k_i$, and it can ship at most $u_i$ units. Store $j$ needs $d_j$ units, and each unit from $i$ to $j$ costs $c_{ij}$. Which centres should open, and who supplies whom, at least total cost?

Choosing which facilities to open, and how to serve customers from them, paying opening plus serving costs, is the **facility location problem**. It mixes yes/no decisions ($y_i = 1$ if centre $i$ opens) with how-much decisions ($x_{ij} \ge 0$, units shipped from $i$ to $j$), which makes it a MILP.

$$
\begin{aligned}
\min\ & \sum_{i \in I} k_i y_i + \sum_{i \in I}\sum_{j \in J} c_{ij} x_{ij}\\
\text{subject to } & \sum_{i \in I} x_{ij} = d_j, && j \in J \quad \text{(every store gets its demand)}\\
& \sum_{j \in J} x_{ij} \le u_i y_i, && i \in I \quad \text{(capacity, and only if open)}\\
& x_{ij} \ge 0, \ \ y_i \in \{0, 1\}.
\end{aligned}
$$

Read the capacity row with each value of $y_i$. If centre $i$ is closed ($y_i = 0$), the right side is 0 and it ships nothing. If it's open, it ships at most $u_i$. A constraint that lets a quantity be positive only when a binary says "yes" is a **linking constraint**. [[l08-modelling-tricks|Chapter 8]] makes it a general trick.

### Worked example: two centres, three stores (Claude's example)

```mermaid
flowchart LR
  locA["Centre A<br/>opening 30, capacity 70"] --> loc1["Store 1<br/>demand 20"]
  locA --> loc2["Store 2<br/>demand 25"]
  locA --> loc3["Store 3<br/>demand 15"]
  locB["Centre B<br/>opening 50, capacity 40"] --> loc1
  locB --> loc2
  locB --> loc3
```

| Unit shipping cost | Store 1 | Store 2 | Store 3 |
|---|---|---|---|
| from A | 1 | 2 | 4 |
| from B | 3 | 1 | 1 |

Written out, the model is: minimise $30y_A + 50y_B + x_{A1} + 2x_{A2} + 4x_{A3} + 3x_{B1} + x_{B2} + x_{B3}$ subject to

$$
\begin{aligned}
& x_{A1} + x_{B1} = 20, \quad x_{A2} + x_{B2} = 25, \quad x_{A3} + x_{B3} = 15 && \text{(demand)}\\
& x_{A1} + x_{A2} + x_{A3} \le 70\,y_A, \quad x_{B1} + x_{B2} + x_{B3} \le 40\,y_B && \text{(linking)}
\end{aligned}
$$

with all $x \ge 0$ and $y_A, y_B \in \{0, 1\}$. There are only four ways to set the binaries, so compare them:

| Open | Shipping plan | Cost |
|---|---|---|
| none | impossible: demand needs an open centre | — |
| B only | impossible: total demand $20 + 25 + 15 = 60$ exceeds B's 40 | — |
| A only | all from A: $20 \cdot 1 + 25 \cdot 2 + 15 \cdot 4 = 130$ | $30 + 130 = 160$ |
| A and B | store 1 from A, stores 2 and 3 from B (load $25 + 15 = 40$, just fits): $20 + 25 + 15 = 60$ | $80 + 60 = 140$ ← best |

Both open, for 140: paying 50 to open B saves 70 in shipping.

### The uncapacitated version

Without capacities, the 2015 official answer makes $x_{ij}$ the *fraction* of store $j$'s demand served by $i$, with $c_{ij}$ the cost of serving all of it from $i$. Then $\sum_i x_{ij} = 1$ for each store, and the link is per pair: $x_{ij} \le y_i$. With quantities instead, the 2017 re-do's answer writes $\sum_j x_{ij} \le \big(\sum_j d_j\big) y_i$: an open centre can at most supply everybody [EXAMS p95, p133].

**What just happened.** Location models have two layers: binaries for opening, continuous flows for serving, and a linking constraint between them. Chapter 1's set cover is the opening layer alone.

> [!question] Exam-style question (October 2024 MAP 1, question 1, 4.5 points)
> At most $n$ centres $i \in I$ serve $m$ stores $j \in J$, with fixed costs $k_i$, unit transport costs $c_{ij}$, demands $d_j$ and capacities $u_i$. The variables are $x_{ij} \ge 0$ and $y_i \in \{0, 1\}$.
>
> (a) They represent: (a) the quantity sent to store $j$ from centre $i$, and whether a centre opens at $i$; (b) that quantity, and whether a *store* opens at $i$; (c) whether store $j$ is served by centre $i$, and whether a centre opens at $i$; (d) that, and whether a store opens at $i$.
>
> (b) Which constraint best models each centre's capacity? (a) $\sum_j d_j x_{ij} \le u_i$; (b) $\sum_j d_j x_{ij} \le u_i y_i$; (c) $\sum_j x_{ij} \le u_i$; (d) $\sum_j x_{ij} \le u_i y_i$; each for $i = 1, \dots, n$.
>
> (c) Write the objective function.

> [!success]- Official answer
>
> *Source: [EXAMS p257]*
>
> **Answer:** (a) (a); (b) (d); (c) $\min \sum_{i \in I}\sum_{j \in J} c_{ij}x_{ij} + \sum_{i \in I} k_i y_i$.
>
> *Why (Claude):* $x_{ij}$ is already a quantity, so multiplying it by $d_j$ in (a) and (b) counts demand twice; that would fit if $x_{ij}$ were a fraction. Option (c) lets a closed centre ship.

**How the MAP asks this:** the February 2022 exam asked for the full model, then a twist: a centre may only open if it ships at least $N$ pallets. The official answer adds a second link, $\sum_j x_{ij} \ge N y_i$ [EXAMS p205]. The set-cover version came in the 2025 MAP 1 re-do (Chapter 1).

*Sources: [W12 p87–88], [W56 p8–9], [MILPN p2–3]*

## 5. Planning over time: lot-sizing

A line makes one product over 6 periods. Producing in a period costs a fixed setup cost plus a cost per unit, and each unit in stock at the end of a period costs a holding cost. You start with no stock and must end with 5. When should you produce, and how much?

Deciding when and how much to produce over a planning horizon, trading setup costs against holding costs, is the **lot-sizing problem**. The data:

| Period $t$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Demand $d_t$ | 10 | 10 | 5 | 20 | 20 | 10 |
| Setup cost $f_t$ | 25 | 25 | 40 | 100 | 100 | 40 |
| Unit cost $c_t$ | 1 | 1 | 1 | 2 | 2 | 1 |
| Holding cost $h_t$ | 3 | 3 | 3 | 1 | 1 | — |

The variables are $x_t \ge 0$, the quantity produced in period $t$; $s_t \ge 0$, the stock at the end of $t$; and $y_t = 1$ if anything is produced in $t$.

Stock flows from one period to the next like water. In each period, what comes in (the previous stock plus production) equals what goes out (demand plus the stock you keep):

```mermaid
flowchart LR
  lotIn["stock in: s(t−1)"] --> lotP(("period t"))
  lotX["production: x(t)"] --> lotP
  lotP --> lotD["demand: d(t)"]
  lotP --> lotOut["stock out: s(t)"]
```

That equation, $s_{t-1} + x_t = d_t + s_t$, is the **inventory balance constraint**. The first period uses the initial stock $S_0$ instead of $s_0$, and the last uses the required final stock $S_{t_{\max}}$ instead of $s_{t_{\max}}$:

$$
\begin{aligned}
\min\ & \sum_{t=1}^{t_{\max}} (f_t y_t + c_t x_t) + \sum_{t=1}^{t_{\max}-1} h_t s_t\\
\text{subject to } & S_0 + x_1 = d_1 + s_1\\
& s_{t-1} + x_t = d_t + s_t, && t = 2, \dots, t_{\max} - 1\\
& s_{t_{\max}-1} + x_{t_{\max}} = d_{t_{\max}} + S_{t_{\max}}\\
& x_t \le M y_t, && t = 1, \dots, t_{\max}\\
& x_t, s_t \ge 0, \ \ y_t \in \{0, 1\}.
\end{aligned}
$$

The row $x_t \le M y_t$ is the linking constraint again: no setup, no production. The constant $M$, a "big M", must be at least the most you'd ever produce in a period. With a capacity $C$, take $M = C$, as the 2025 official answer does. Without one, total demand plus the final stock works: here $75 + 5 = 80$ (Claude).

### Worked example: checking the optimal plan

Check the official optimal plan row by row, using $s_t = s_{t-1} + x_t - d_t$:

| $t$ | $x_t$ | $y_t$ | Stock $s_t$ | Setup $f_t y_t$ | Production $c_t x_t$ | Holding $h_t s_t$ |
|---|---|---|---|---|---|---|
| 1 | 10 | 1 | $0 + 10 - 10 = 0$ | 25 | 10 | 0 |
| 2 | 15 | 1 | $0 + 15 - 10 = 5$ | 25 | 15 | $3 \times 5 = 15$ |
| 3 | 0 | 0 | $5 + 0 - 5 = 0$ | 0 | 0 | 0 |
| 4 | 40 | 1 | $0 + 40 - 20 = 20$ | 100 | $2 \times 40 = 80$ | $1 \times 20 = 20$ |
| 5 | 0 | 0 | $20 + 0 - 20 = 0$ | 0 | 0 | 0 |
| 6 | 15 | 1 | $0 + 15 - 10 = 5$ (the final stock) | 40 | 15 | — |
| Total | | | | 190 | 120 | 35 |

The total is $190 + 120 + 35 = 345$, as in the notes. Period 3's demand of 5 is made in period 2 and held for 15, which beats a setup of 40. Period 5's 20 units are made in period 4 and held for 20, which beats a setup of 100. (Claude checked all $2^6 = 64$ setup patterns: 345 is the minimum.)

**What just happened.** Lot-sizing is a chain of balance equations plus one linking constraint per period. Stock connects the periods: it's the inter-activity information.

> [!question] Exam-style question (October 2024 MAP 1, question 4, 2 points)
> In the lot-sizing model, $x_t$ is production in period $t$, $s_t$ the stock at the end of period $t$ and $d_t$ the demand. The balance constraint for the middle periods is: (a) $s_{t-1} + x_t = d_t + s_{t+1}$; (b) $s_t + x_t = d_t + s_t$; (c) $s_{t-1} + x_{t-1} = d_t + s_t$; (d) $s_{t-1} + x_t = d_t + s_t$; each for $t = 2, \dots, t_{\max} - 1$.

> [!success]- Official answer
>
> *Source: [EXAMS p258]*
>
> **Answer: (d).** *Why (Claude):* stock in plus this period's production equals this period's demand plus stock out. Option (b) cancels $s_t$ and says nothing about stock; (a) and (c) mix up the periods.

**How the MAP asks this:** this question, and the whole October 2025 MAP 1 modelling group in [[l07-building-milp-models#Putting it together]].

*Sources: [CPX p13–16], [CPXN p10–12]*

## 6. Tours: the travelling salesperson

A salesperson starts at a depot (location 1), visits each city exactly once and returns. The distance $t_{ij}$ from $i$ to $j$ may differ from $t_{ji}$. Finding the shortest such round trip is the **travelling salesperson problem** (TSP). The decision is the order: $x_{ij} = 1$ if $j$ comes right after $i$.

With $V$ the set of all locations, "each location is left once and entered once" gives two families of assignment constraints:

$$
\begin{aligned}
\min\ & \sum_{i \in V}\sum_{j \ne i} t_{ij}x_{ij}\\
\text{subject to } & \sum_{j \ne i} x_{ij} = 1, \quad \sum_{j \ne i} x_{ji} = 1, && i \in V \quad \text{(leave once, enter once)}\\
& x_{ij} \in \{0, 1\}.
\end{aligned}
$$

They're not enough. With $|V| = 5$, the choice $x_{13} = x_{31} = 1$ and $x_{24} = x_{45} = x_{52} = 1$ satisfies them, yet it's two separate loops:

```mermaid
flowchart LR
  tsp1(("1 depot")) --> tsp3((3))
  tsp3 --> tsp1
  tsp2((2)) --> tsp4((4))
  tsp4 --> tsp5((5))
  tsp5 --> tsp2
```

A loop that passes only through cities, disconnected from the depot, is a **subtour**, and the model needs extra constraints to forbid them.

### The MTZ constraints

Give each city $i \ne 1$ a position variable $u_i$: its place in the trip. The rule "if $x_{ij} = 1$, then $j$ comes after $i$", written linearly, is the **MTZ constraints** (after Miller, Tucker and Zemlin):

$$
\begin{aligned}
& u_i - u_j + (|V| - 1)\,x_{ij} \le |V| - 2, && i, j \in V \setminus \{1\},\ i \ne j\\
& 1 \le u_i \le |V| - 1, && i \in V \setminus \{1\}.
\end{aligned}
$$

Read it with both values of $x_{ij}$. If $x_{ij} = 1$, it becomes $u_i - u_j \le -1$, so $u_j \ge u_i + 1$: $j$ comes later. If $x_{ij} = 0$, it says $u_i - u_j \le |V| - 2$, which always holds because every $u$ lies between 1 and $|V| - 1$. So it only bites on arcs actually used.

### Worked example: MTZ kills the subtour

With $|V| = 5$ the constraints read $u_i - u_j + 4x_{ij} \le 3$ with $1 \le u_i \le 4$. Take the subtour $2 \to 4 \to 5 \to 2$:

- $x_{24} = 1$ gives $u_4 \ge u_2 + 1$.
- $x_{45} = 1$ gives $u_5 \ge u_4 + 1$.
- $x_{52} = 1$ gives $u_2 \ge u_5 + 1$.

Chaining them, $u_2 \ge u_5 + 1 \ge u_4 + 2 \ge u_2 + 3$: impossible, because positions can't keep rising around a loop. Arcs touching the depot have no MTZ constraint, so the only loop allowed passes through the depot: a full tour.

A real tour passes. For $1 \to 2 \to 4 \to 5 \to 3 \to 1$, set $u_2 = 1$, $u_4 = 2$, $u_5 = 3$, $u_3 = 4$. Each used arc gives $-1 + 4 = 3 \le 3$, and every unused arc gives $u_i - u_j \le 4 - 1 = 3$.

Older papers number the depot 0 and the cities $1, \dots, n$, so $|V| = n + 1$ and the constraint reads $u_i - u_j + n\,x_{ij} \le n - 1$ [EXAMS p53, p108].

**What just happened.** A TSP is an assignment model (one exit, one entry) plus subtour elimination. MTZ does it with positions that must grow along every used arc.

> [!question] Exam-style question (November 2022 MAP 1 re-do, question 5, 2 points)
> Which statements about the travelling salesperson problem are correct? (a) A solution is a circuit that starts and ends at the depot and visits every city exactly once. (b) A subtour is such a circuit. (c) A solution is a circuit that passes only through cities, disconnected from the depot. (d) A subtour is a circuit that passes only through cities, disconnected from the depot.

> [!success]- Official answer
>
> *Source: [EXAMS p226]*
>
> **Answer: (a) and (d).** *Why (Claude):* (b) and (c) swap the two definitions.

**How the MAP asks this:** short statement questions, as above and in the November 2024 re-do (the subtour definition again) [EXAMS p263]. Older papers asked for the whole model.

*Sources: [W12 p84], [CPX p17–20], [CPXN p13–16], [RES p7–9]*

## 7. One machine, many jobs: scheduling

A machine processes jobs one at a time. Job $j$ takes $p_j$ minutes, and if job $j$ comes right after job $i$, the machine first needs a setup of $s_{ij}$ minutes. In what order should the jobs run so that everything is done as early as possible?

The time job $j$ finishes is its **completion time** $C_j$. The completion time of the last job is the **makespan**, which you minimise here. The variables are $x_{ij} = 1$ if job $j$ runs immediately after job $i$; $y_j = 1$ if job $j$ runs first; the completion times $C_j \ge 0$; and the makespan $Z$.

| Constraint | In words |
|---|---|
| $\sum_j y_j = 1$ | exactly one job goes first |
| $y_j + \sum_{i \ne j} x_{ij} = 1$ for every $j$ | every job is either first or has exactly one job just before it |
| $\sum_{i \ne j} x_{ji} \le 1$ for every $j$ | every job has at most one job just after it (the last has none) |
| $C_j \ge p_j$ for every $j$ | no job finishes before its own processing time |
| $C_j \ge C_i + s_{ij} + p_j - M(1 - x_{ij})$ for every $i \ne j$ | if $j$ follows $i$, it finishes at least a setup and its own processing after $i$ |
| $Z \ge C_j$ for every $j$ | the makespan is at least every completion time |

The objective is $\min Z$. The fifth row is a linking constraint: if $x_{ij} = 0$, the $-M$ makes it harmless. The last row turns "minimise the largest $C_j$" into linear constraints; [[l08-modelling-tricks|Chapter 8]] explains both tricks. Like MTZ positions, the completion times must grow along the chain, so they also prevent subtours.

### Worked example: six jobs

Six jobs have processing times $p = (1, 5, 5, 3, 4, 2)$ minutes and these setup times $s_{ij}$ (row $i$ = the job before, column $j$ = the job after):

| | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | – | 2 | 5 | 6 | 3 | 5 |
| **2** | 7 | – | 2 | 1 | 3 | 5 |
| **3** | 2 | 6 | – | 8 | 8 | 7 |
| **4** | 9 | 2 | 3 | – | 3 | 1 |
| **5** | 1 | 3 | 5 | 6 | – | 2 |
| **6** | 9 | 8 | 7 | 2 | 4 | – |

The official optimal order is $3 \to 1 \to 5 \to 2 \to 4 \to 6$. Its completion times, each from the previous one with $C_j = C_i + s_{ij} + p_j$:

- $C_3 = p_3 = 5$ (first job, no setup).
- $C_1 = 5 + s_{31} + p_1 = 5 + 2 + 1 = 8$.
- $C_5 = 8 + s_{15} + p_5 = 8 + 3 + 4 = 15$.
- $C_2 = 15 + s_{52} + p_2 = 15 + 3 + 5 = 23$.
- $C_4 = 23 + s_{24} + p_4 = 23 + 1 + 3 = 27$.
- $C_6 = 27 + s_{46} + p_6 = 27 + 1 + 2 = 30$.

The makespan is $Z = 30$ minutes. (Claude checked all 720 orders: 30 is the minimum, and five other orders tie.)

### Just in time: earliness and tardiness

Now give each job a due date $d_j$, and aim to finish each job close to it. How long a job finishes before its due date is its **earliness** $E_j \ge 0$. How long it finishes after is its **tardiness** $T_j \ge 0$. One equation per job links them to the completion time, and weights $\alpha$ and $\beta$ price them:

$$
C_j + E_j - T_j = d_j \ \text{ for every } j, \qquad \min \sum_j (\alpha E_j + \beta T_j).
$$

A job finishing 3 minutes early has $E_j = 3$ and $T_j = 0$. Minimising keeps one of the two at 0, since raising both equally still fits the equation but costs more (Claude). The other constraints stay.

Since $C_j$ only has a lower bound, the machine may sit idle between jobs, which can help reach a due date. To forbid idle time, add the matching upper bound $C_j \le C_i + s_{ij} + p_j + M(1 - x_{ij})$.

**What just happened.** Scheduling uses TSP-like order variables plus completion times that grow along the order. A new goal (makespan, or earliness and tardiness) changes only the objective and a few rows.

> [!question]- Check yourself: earliness and tardiness in the six-job schedule
> The due dates are $d = (13, 10, 22, 5, 17, 20)$. In the order above, what are $E$ and $T$ for job 2 and for job 3?
>
> *Answer:* job 2 finishes at 23 with due date 10, so $T_2 = 13$ and $E_2 = 0$. Job 3 finishes at 5 with due date 22, so $E_3 = 17$ and $T_3 = 0$. Check with $C_j + E_j - T_j = d_j$: $23 + 0 - 13 = 10$ and $5 + 17 - 0 = 22$. (Claude, from the official due dates.)

**How the MAP asks this:** one 2-point multiple-choice item at a time. October 2022 asked how the makespan is linearised ($Z \ge C_j$); October 2023 asked for the earliness–tardiness equation (official form $C_j - T_j + E_j = d_j$). The November 2023 and 2024 re-dos asked which big-M sequencing rows are correct: the lower bound, and in 2024 also the upper bound [EXAMS p214, p238, p243, p263].

*Sources: [CPX p5–12], [CPXN p5–9, p16]*

## 8. Cutting stock: count patterns, not cuts

A wood company cuts 70 cm planks into grilling planks. A customer orders 100 pieces of 22 cm, 150 of 20 cm and 80 of 12 cm. Offcuts and surplus pieces are waste. How should the planks be cut to waste as little as possible?

Rather than model every saw cut, list every way one plank can be cut, then decide how many planks to cut each way. One way of cutting a single plank is a **cutting pattern**. Meeting an order for pieces by cutting stock items with patterns is the **cutting stock problem**. Here ten patterns leave no room for another piece:

![[l07-cutting-patterns.svg]]
*Each bar is one 70 cm plank; hatched is waste. Names M1–M10 as in the official solution; Claude checked the list is complete.*

So let $x_j$ be the number of planks cut with pattern $M_j$, a whole number. Let $a_{ij}$ be the number of pieces of size $i$ in pattern $j$, read from the figure, and $b_i$ the order. Each size needs enough pieces, $\sum_j a_{ij}x_j \ge b_i$:

$$
\begin{aligned}
3x_1 + 2x_2 + x_3 + 2x_6 + x_7 + x_9 &\ge 100 && \text{(22 cm)}\\
x_2 + 2x_3 + 3x_4 + 2x_5 + x_7 + x_{10} &\ge 150 && \text{(20 cm)}\\
2x_5 + 2x_6 + 2x_7 + 5x_8 + 4x_9 + 4x_{10} &\ge 80 && \text{(12 cm)}
\end{aligned}
$$

It's $\ge$, not $=$, because hitting every order exactly may be impossible. The official objective adds the offcuts, $4x_1 + 6x_2 + 8x_3 + 10x_4 + 6x_5 + 2x_6 + 4x_7 + 10x_8 + 0x_9 + 2x_{10}$, to the surplus pieces weighted by length, $22s_1 + 20s_2 + 12s_3$, where $s_i$ is row $i$'s left side minus its right side.

> [!tip] Claude's take: minimising waste is minimising planks
> The ordered pieces total $22 \cdot 100 + 20 \cdot 150 + 12 \cdot 80 = 6160$ cm, and everything else is waste: offcuts plus surplus equal $70\sum_j x_j - 6160$. So minimising waste means minimising $\sum_j x_j$, the 2023 MAP's objective. The best plan uses 97 planks, for example 12 × M1, 65 × M3 and 20 × M10, wasting 630 cm.

**What just happened.** The decision moved from "where to cut" to "how often to use each pattern", which keeps the model small and linear. Listing the patterns is the real modelling work.

> [!question] Exam-style question (October 2023 MAP 1, question 1, 4.5 points)
> Metal rolls are cut into $m$ kinds of piece; piece $i$ is ordered $b_i$ times. Rolls can be cut in $n$ patterns $C_j$, and $c_{ij}$ is how often piece $i$ appears in pattern $C_j$. Meet the order using as few rolls as possible.
>
> (a) The variables: (a) $x_j \ge 0$, the rolls cut with pattern $C_j$; (b) as (a), but integer; (c) as (a), but binary; (d) none of these.
>
> (b) Demand: (a) $\sum_{j=1}^{n} c_{ij}x_j \le b_i$ for all $i$; (b) $\sum_{j=1}^{n} c_{ij}x_j \ge b_i$ for all $i$; (c) $\sum_{i=1}^{m} c_{ij}x_j \le b_i$ for all $j$; (d) $\sum_{i=1}^{m} c_{ij}x_j \ge b_i$ for all $j$.
>
> (c) "Any objective function can be considered": true or false?

> [!success]- Official answer
>
> *Source: [EXAMS p237]*
>
> **Answer:** (a) (b); (b) (b); (c) false: the objective is $\min \sum_{j=1}^{n} x_j$.
>
> *Why (Claude):* binary would allow each pattern only once. In (b), piece $i$ owns the demand, so tag $i$ and sum over the patterns $j$; (c) and (d) tag $j$ but use $b_i$. And this is no feasibility problem: a thousand extra rolls is feasible but clearly worse.

**How the MAP asks this:** the group above. The planks exercise is the course's own version.

*Sources: [WOOD p1], [W34 p13], [RES p1]*

## 9. The rest of the catalogue

The MAPs since 2022 rarely ask about the course's other standard models, so learn to recognise them, not memorise them.

| Model | Story | Variables | Key constraints | Objective | Asked |
|---|---|---|---|---|---|
| Assignment | $n$ workers to $n$ jobs, cost $c_{ij}$ | $x_{ij}$ binary | $\sum_j x_{ij} = 1$ for every $i$; $\sum_i x_{ij} = 1$ for every $j$ | $\min \sum c_{ij}x_{ij}$ | Chapter 14 solves it |
| Set covering | cheapest sites so every element is covered | $y_j$ binary | $\sum_j a_{ij}y_j \ge 1$ for every element $i$ | $\min \sum c_j y_j$ | 2025 MAP 1 re-do (Chapter 1), 2016 |
| Bin packing | boxes of size $s_i$ into identical containers of capacity $B$ | $x_{ij}$, $y_j$ binary | $\sum_j x_{ij} = 1$; $\sum_i s_i x_{ij} \le B y_j$ | $\min \sum_j y_j$ | 2021 exam |
| Minimum spanning tree | connect all nodes at least total edge cost | $x_e$ binary per edge | $\sum_e x_e = \lvert V\rvert - 1$; each cycle of $k$ edges keeps at most $k - 1$ | $\min \sum c_e x_e$ | 2013 final; Chapter 14 |
| Satisfiability (SAT) | can a formula in conjunctive normal form (an AND of OR-clauses) be made true? | a binary per statement, plus $\alpha$ | $\alpha + {}$(the clause's statements) $\ge 1$ for every clause | $\min \alpha$; satisfiable if $\alpha = 0$ | 2024 MAP 1; [[l08-modelling-tricks\|Chapter 8]] |
| $k$-cluster sum | split elements into $k$ groups with small distances inside groups | $x_i^\ell$: $i$ in group $\ell$; $y_{ij}^\ell$: both in $\ell$ | $\sum_\ell x_i^\ell = 1$; $y_{ij}^\ell = 1$ exactly when $x_i^\ell = x_j^\ell = 1$ | $\min \sum c_{ij}y_{ij}^\ell$ | 2012 2nd partial |
| $n$-queens | place $n$ queens so none attacks another | $x_{ij}$ binary | one per row and per column; at most one per diagonal | none: feasibility | 2014 1st partial |
| Job sequencing with deadlines | most jobs on time, within a tardiness budget | start times, on-time binaries | "$i$ before $j$ or $j$ before $i$" ([[l08-modelling-tricks\|Chapter 8]]) | max jobs on time | 2014, 2015 |
| Fewest unsatisfied equations | an $x$ that breaks as few equations of $Ax = b$ as possible | $x$, deviations, binary $y_i$ | binary $y_i$ must be 1 when equation $i$ deviates ([[l08-modelling-tricks\|Chapter 8]]) | $\min \sum y_i$ | 2013 final |

> [!warning] A sign slip in the sources
> For the minimum $k$-cluster sum, the slide and the 2012 official answer write *maximise*. The handwritten notes minimise, as the name says and as in the table.

**What just happened.** The same building blocks keep returning: assignment constraints, capacities, linking constraints, and "both" or "either" conditions that [[l08-modelling-tricks|Chapter 8]] teaches.

> [!question]- Check yourself: October 2024 MAP 1, question 5 (2 points)
> The satisfiability problem asks whether a formula in conjunctive normal form is true… (a) for all assignments of the statements; (b) for some assignment; (c) false for some assignment; (d) false for all assignments.
>
> **Answer: (b).** *Why (Claude):* the model looks for one truth assignment that makes every clause true; $\alpha = 0$ at the optimum means one exists.
>
> *Source: [EXAMS p258]*

**How the MAP asks this:** rarely since 2022; older papers asked for full models ([[l07-building-milp-models#Practice]]).

*Sources: [W12 p80–91], [W56 p3–18], [MILPN p1–5], [RES p6]*

## Putting it together

Here's the October 2025 MAP 1's modelling group, the most recent one with official answers. Try it first [EXAMS p278].

> [!question] Exam-style question (October 2025 MAP 1, question 1, 4.5 points)
> One product, periods $T = \{1, \dots, N\}$, demand $d_t$. Producing in period $t$ costs a setup $f_t$ plus $c_t$ per unit, up to a capacity $C$. Stock at the end of a period costs $h_t$ per unit. No stock at the start or the end. Meet all demand at least total cost. The variables are $x_t \ge 0$ for $t \in T$, $s_t \ge 0$ for $t \in T \setminus \{N\}$, and $y_t \in \{0, 1\}$ for $t \in T$.
>
> (a) They represent, in order: (a) stock, production, whether production occurs; (b) whether production occurs, stock, production; (c) production, whether production occurs, stock; (d) production, stock, whether production occurs.
>
> (b) Which constraint models demand in period 2? (a) $s_2 + x_2 = d_2 + s_3$; (b) $s_1 + x_2 = d_2 + s_2$; (c) $s_3 + x_2 = d_2 + s_2$; (d) $s_2 + x_2 = d_2 + s_1$.
>
> (c) Write big-M constraints linking $x$ and $y$, and suggest a value for $M$.

> [!success]- Official answer, worked through the recipe
>
> *Source: [EXAMS p277–278]*
>
> **Answer:** (a) (d); (b) (b); (c) $x_t \le M y_t$ for $t = 1, \dots, N$, with $M = C$.
>
> *The recipe (Claude):* the activity is producing in each period. Sets: periods $T$. Parameters: $d_t, f_t, c_t, h_t, C$. Variables: as in (a); $s_N$ is missing because the final stock is 0. Constraints: one balance per period, $s_{t-1} + x_t = d_t + s_t$, with no stock before period 1 and none after period $N$; for $t = 2$ that's option (b). Then one link per period, $x_t \le C y_t$: it forbids production without a setup *and* enforces the capacity, so $M = C$ is the natural choice. Objective: $\min \sum_t (f_t y_t + c_t x_t) + \sum_{t < N} h_t s_t$.

> [!tip] For the group project
> The project report must specify the MILP model [PROJ p2]. Write it in the recipe's order: sets, parameters with units, variables with meaning and type, constraints with a one-line explanation and their "for every" tag, then the objective. A small hand-checkable instance, like section 4's, catches modelling errors before CPLEX does (Claude).

## Key takeaways

- Ask what must be found about the main activity: that gives the decision variables. Then follow the recipe: sets, parameters, variables (meaning, indices, type), constraints, objective.
- Splittable amounts are continuous, counts are integer, yes/no decisions are binary. A table of values per level becomes one binary per (level, activity).
- The "for every" indices plus the summed index are exactly the variable's indices, and the "for every" index names who owns the limit.
- Feasibility problems (Sudoku, the merchant, $n$-queens) accept any objective; the others don't.
- Knapsack family: capacity per container, limit per item. Location: open binaries, flows, and the link $\sum_j x_{ij} \le u_i y_i$. Lot-sizing: $s_{t-1} + x_t = d_t + s_t$ and $x_t \le M y_t$.
- TSP: one exit and one entry per location, plus MTZ, $u_i - u_j + (|V| - 1)x_{ij} \le |V| - 2$, to kill subtours. Scheduling: order variables plus completion times; makespan via $Z \ge C_j$; just in time via $C_j + E_j - T_j = d_j$.
- Cutting stock: list the patterns, then count planks per pattern with $\sum_j a_{ij}x_j \ge b_i$.

## Words to know

| Term | Meaning |
|---|---|
| activity | Something the system does that you can decide about; finding the main one gives the decision variables |
| intra-activity information | Facts about one activity on its own; they become one constraint per activity |
| inter-activity information | Facts that link activities; they become constraints that span several activities |
| pure integer linear program | A linear model whose variables are all integer (PILP) |
| binary integer linear program | A linear model whose variables are all binary (BILP) |
| feasibility problem | A problem that asks only for some feasible solution, so any objective works |
| assignment constraint | "Exactly one of these binaries is 1": $\sum x = 1$ |
| knapsack problem | Choose items of maximum total value whose total weight fits a capacity |
| multiple knapsack problem | The knapsack problem with several knapsacks, each with its own capacity |
| generalised assignment problem | Assign objects to bins at most once each, with bin-dependent profits and weights and a capacity per bin |
| facility location problem | Choose which facilities to open and how to serve customers from them, paying opening plus serving costs |
| linking constraint | A constraint that lets a quantity be positive only when a binary is 1, such as $\sum_j x_{ij} \le u_i y_i$ |
| lot-sizing problem | Decide when and how much to produce over several periods, trading setup costs against holding costs |
| inventory balance constraint | $s_{t-1} + x_t = d_t + s_t$: stock in plus production equals demand plus stock out |
| travelling salesperson problem | Find the shortest round trip from a depot that visits every city exactly once (TSP) |
| subtour | A loop through cities only, disconnected from the depot |
| MTZ constraints | $u_i - u_j + (\lvert V\rvert - 1)x_{ij} \le \lvert V\rvert - 2$ with position variables $u_i$; they forbid subtours |
| completion time | $C_j$: when job $j$ finishes |
| makespan | The completion time of the last job |
| earliness | $E_j$: how long before its due date job $j$ finishes (0 if not early) |
| tardiness | $T_j$: how long after its due date job $j$ finishes (0 if not late) |
| cutting pattern | One way of cutting a single stock item (a plank, a roll) into pieces |
| cutting stock problem | Meet an order for pieces by cutting stock items with patterns, using as little material as possible |

## What to skip

- **Systems theory and "what is a problem" (W34 p5–9):** background reading. Keep only section 1's activity question.
- **The to-do list after the standard models (W12 p92):** build instances, solve them with CPLEX, find applications. Project practice, never examined.
- **The job-sequencing example and its feasible-set picture (W56 p13–15):** an either-or constraint, which [[l08-modelling-tricks|Chapter 8]] teaches.
- **The Dantzig–Fulkerson–Johnson subtour constraints (RES p7):** one per subset of cities, so exponentially many. MTZ is what the CPLEX example and the MAPs use.
- **The list of TSP solution approaches (RES p10):** exact methods, heuristics and metaheuristics come in Chapters 9–11 and [[l16-heuristics-and-metaheuristics|16]].

## Practice

- **Warm-up:** the check questions in sections 1, 2, 7 and 9.
- **Peterson & Johnson:** five projects with profits 1, 1.8, 1.6, 0.8 and 1.4 (million dollars) need 6, 12, 10, 4 and 8 of a 20 million budget. Write a BIP model [W12 p97].

> [!success]- Official answer
>
> *Source: [RES p4]*
>
> $\max x_1 + 1.8x_2 + 1.6x_3 + 0.8x_4 + 1.4x_5$ subject to $6x_1 + 12x_2 + 10x_3 + 4x_4 + 8x_5 \le 20$, $x_j \in \{0, 1\}$: a knapsack. *Claude's check:* the best choice is projects 1, 3 and 4, using exactly 20 for a profit of 3.4.

- **Grilling planks:** cover the figure in section 8, list the ten patterns yourself, then write the model.
- **Every MAP 1 modelling group since 2022:** multiple choice, with official answers in the scans (in 2025, letters in the answer table on the cover).

| Paper | Story | Where it's taught |
|---|---|---|
| [[map1-2022-10-17#Q1a\|October 2022 MAP 1, Q1]] and Q4 | Sudoku; makespan | [[l07-building-milp-models#2. Feasibility problems when any objective works\|Section 2]] (worked), [[l07-building-milp-models#7. One machine, many jobs scheduling\|section 7]] |
| [[map1-redo-2022-11-14#Q1a\|November 2022 re-do, Q1]] and Q5 | Contiguous sequence (parts a–b are [[l08-modelling-tricks\|Chapter 8]]); TSP | Section 2, [[l07-building-milp-models#6. Tours the travelling salesperson\|section 6]] (worked) |
| [[map1-2023-10-11#Q1a\|October 2023 MAP 1, Q1]], Q4, Q5 | Cutting stock; knapsack; just in time | [[l07-building-milp-models#8. Cutting stock count patterns, not cuts\|Section 8]] (worked), sections 3 and 7 |
| [[map1-redo-2023-11-06#Q1a\|November 2023 re-do, Q1]] and Q5 | Multiple knapsack with copies; sequencing big-M | [[l07-building-milp-models#3. Knapsacks items, capacities and copies\|Section 3]] (worked), section 7 |
| [[map1-2024-10-04#Q1a\|October 2024 MAP 1, Q1]], Q4, Q5 | Capacitated facility location; lot-sizing balance; SAT | [[l07-building-milp-models#4. Location open sites, then serve customers\|Section 4]], [[l07-building-milp-models#5. Planning over time lot-sizing\|section 5]], [[l07-building-milp-models#9. The rest of the catalogue\|section 9]] (all worked) |
| [[map1-redo-2024-11-06#Q1a\|November 2024 re-do, Q1]], Q4, Q5 | Generalised assignment; sequencing big-M; TSP | Section 3 (worked), sections 7 and 6 |
| [[map1-2025-10-03#Q1a\|October 2025 MAP 1, Q1]] | Lot-sizing with setups and capacity | [[l07-building-milp-models#Putting it together]] (worked) |
| [[map1-redo-2025-11-05#Q1a\|November 2025 re-do, Q1]] | Wi-Fi set covering | [[l01-how-or-works#3. The three parts of every model\|Chapter 1, section 3]] (worked) |

- **Older open questions:** write the full model, then compare it with the handwritten answer.

| Paper | Model | Page in EXAMS |
|---|---|---|
| January 2014 re-do (2nd partial) | TSP (computer wiring) | p53 |
| October 2014 1st partial | $n$-queens | p59 |
| December 2015 2nd partial | Uncapacitated facility location | p95 |
| January 2016 re-do (2nd partial) | TSP | p108 |
| December 2016 2nd partial | Set covering: 6 elements, 7 weighted subsets | p122 |
| January 2017 re-do (1st partial) | Facility location with $M = \sum_j d_j$ | p133 |
| [[final-2021-11-25#I.1\|November 2021 exam]], version C | Bin packing, then a profit objective | p199 |
| [[final-2022-02-23#I.1\|February 2022 exam]] | Facility location with a minimum throughput | p205 |

## Slide map

| Section | Slides and notes (PDF pages) |
|---|---|
| 1. A recipe for any model | W34 p4–16 · W78 p6–7 · W12 p95–96 · RES p3 |
| 2. Feasibility problems | W12 p94, p98 · W34 p14–15 · RES p2, p5 · EXAMS p213, p225, p237 |
| 3. Knapsacks | CPX p2–4 · CPXN p1 · W12 p86 · EXAMS p238, p242, p262 |
| 4. Location | W12 p87–88 · W56 p8–9 · MILPN p2–3 · EXAMS p95, p133, p205, p257 |
| 5. Lot-sizing | CPX p13–16 · CPXN p10–12 · EXAMS p258 |
| 6. Tours | W12 p84 · CPX p17–20 · CPXN p13–16 · RES p7–9 · EXAMS p53, p108, p226, p263 |
| 7. Scheduling | CPX p5–12 · CPXN p5–9, p16 · EXAMS p214, p238, p243, p263 |
| 8. Cutting stock | WOOD p1 · W34 p13 · RES p1 · EXAMS p237 |
| 9. The rest of the catalogue | W12 p80–91 · W56 p3–18 · MILPN p1–5 · RES p6 · EXAMS p10, p23–24, p59, p199, p258 |
| Putting it together | EXAMS p277–278 · PROJ p2 |
| Skipped (see What to skip) | W34 p5–9 · W12 p92 · W56 p13–15 · RES p7, p10 |
