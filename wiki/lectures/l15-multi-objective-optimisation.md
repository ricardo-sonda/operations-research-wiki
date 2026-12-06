---
title: "Chapter 15 · Multi-objective optimisation"
type: lecture
chapter: 15
sources: [W1112, MOEX, EXR, EXAMS]
map: 2
tier: must
hours: 3
topics: []
tags: [lecture, multi-objective]
updated: 2026-12-06
---

> [!abstract] In this chapter
> What "best" means when two goals pull apart: dominance, efficient solutions, and the methods that find them (the bi-objective simplex, weighted sums, the ε-constraint method, achievement functions, and labels with two values). MAP 2: every MAP 2 from 2022 to 2025 had a multi-objective group, worth 4–8 of its 20 points. Time: about 3 hours.

## Before you start

- **[[l04-simplex-tableau|Chapter 4]]:** reduced costs $z_j - c_j$, the ratio test and pivoting. Section 4 runs the same tableau with two objective rows.
- **[[l09-knapsack-and-dynamic-programming|Chapter 9]]:** the knapsack network and its [predecessor, value] labels. Section 10 gives every label two values.
- **[[l12-network-flows|Chapter 12]] and [[l13-shortest-paths-and-max-flow|Chapter 13]]:** the network simplex and shortest-path labels, needed only for the short sections 5 and 11.

## What you'll be able to do

- Say which outcome vectors in a list are dominated, for maximised or minimised objectives.
- Read a criterion-space figure: which non-dominated vectors are supported, and which ones weighted sums, the ε-constraint method or an achievement function will find.
- Write the bi-objective knapsack labels of a state in a dynamic-programming network.
- Run the bi-objective simplex method from the optimum of one objective to the optimum of the other.

## 1. Two objectives: decision space and criterion space

Suppose you want high profit and low pollution. The most profitable plan is rarely the cleanest, so no single plan is "the optimum". Instead you look for plans that can't be improved on one goal without getting worse on another. Here is the course's small example, with two objectives to maximise:

$$
\begin{aligned}
\max\ z_1 &= -3x_1 - x_2\\
\max\ z_2 &= x_1 + 2x_2\\
\text{subject to } & x_2 \le 3, \quad 3x_1 - x_2 \le 6, \quad x_1, x_2 \ge 0.
\end{aligned}
$$

The first objective wants $x_1$ and $x_2$ small, the second wants them large, so they conflict.

You can look at this problem in two pictures. The **decision space** is the familiar plane of $(x_1, x_2)$, where the feasible region $X$ lives. Here $X$ has corners $x^1 = (0, 0)$, $x^2 = (0, 3)$, $x^3 = (3, 3)$ and $x^4 = (2, 0)$. Superscripts number solutions; subscripts number variables and objectives.

The **criterion space** has one axis per objective. Each feasible $x$ lands on the point $(z_1(x), z_2(x))$, its **outcome vector** (the slides also say criterion vector). The corners give $z^1 = (0, 0)$, $z^2 = (0 - 3,\ 0 + 6) = (-3, 6)$, $z^3 = (-9 - 3,\ 3 + 6) = (-12, 9)$ and $z^4 = (-6, 2)$. The set of all outcome vectors is written $Z$.

![[l15-decision-criterion-space.svg]]
*Left: the feasible region $X$ in the decision space. Right: its image $Z$ in the criterion space. The thick green lines and the blue cones are explained in sections 2–3. Redrawn from the Weeks 11–12 slides.*

Because both objectives are linear, $Z$ is again a straight-sided region whose corners are images of corners (Claude). So you draw $Z$ by mapping the corners and joining them in the same order.

> [!question]- Check yourself: where does the point $x = (1, 3)$ land in the criterion space?
> $z_1 = -3 - 3 = -6$ and $z_2 = 1 + 6 = 7$, so at $(-6, 7)$: on the edge from $z^2$ to $z^3$, because $(1, 3)$ is on the edge from $x^2$ to $x^3$.

**How the MAP asks this:** most MAP 2 multi-objective questions show a criterion-space figure and ask about its points, as in sections 6–9.

*Sources: [W1112 p5–9]*

## 2. Dominance: when one outcome is simply better

Take two outcome vectors with both objectives maximised. If the first is at least as good in every objective and strictly better in at least one, you'd never pick the second. That's dominance.

In symbols, write $z'$ and $z''$ for two outcome vectors. Then $z'$ **dominates** $z''$ if $z'_\ell \ge z''_\ell$ for every objective $\ell$ and $z'_\ell > z''_\ell$ for at least one. For example, $(10, 12, 15)$ dominates $(10, 12, 10)$: two ties and one win.

A stronger version asks for a win everywhere: $z'$ **strongly dominates** $z''$ if $z'_\ell > z''_\ell$ for every $\ell$. So $(10, 12, 15)$ strongly dominates $(5, 11, 10)$ but not $(10, 12, 10)$.

A vector in $Z$ is **non-dominated** if no other vector in $Z$ dominates it. The set of these is written $N$, often called the Pareto front. For a minimised objective, flip every inequality: smaller is better.

### The method

1. Check each objective's direction: max or min.
2. Sort the vectors by $z_1$, best first.
3. Walk down the list. A vector is non-dominated when its $z_2$ is strictly better than every $z_2$ above it. Watch ties on $z_1$: the one with the worse $z_2$ is dominated (Claude's shortcut).

### Worked example: the October 2025 MAP 2, question 5

Both objectives are maximised; the vectors are $(6, 7)$, $(6, 10)$, $(11, 4)$, $(10, 7)$ and $(3, 9)$. Which of the first four are dominated? Sorted by $z_1$: $(11, 4)$, $(10, 7)$, then the tie $(6, 10)$ and $(6, 7)$, then $(3, 9)$.

- $(11, 4)$ has the best $z_1$: non-dominated.
- $(10, 7)$: its 7 beats the 4 above it: non-dominated.
- $(6, 10)$: its 10 beats everything above: non-dominated.
- $(6, 7)$: $(6, 10)$ ties on $z_1$ and wins on $z_2$, so it dominates $(6, 7)$; so does $(10, 7)$.

Only (a), "$(6, 7)$ is dominated", is correct: the official answer [EXAMS p283, p286].

The November 2025 re-do asked the same with two *minimised* objectives and the vectors $(3, 4)$, $(6, 2)$, $(1, 8)$, $(1, 7)$, $(4, 4)$ and $(2.5, 3.5)$. Now $(2.5, 3.5)$ is smaller in both objectives than $(3, 4)$ and $(4, 4)$, so both are dominated. $(1, 7)$ has the smallest $z_1$ and $(6, 2)$ the smallest $z_2$, so neither is. The official answer is (a) and (c) [EXAMS p295, p298].

**What just happened.** Dominance compares two vectors objective by objective. The classic slip is a tie: $(6, 7)$ is dominated by $(6, 10)$ although they share $z_1$, because one strict win is enough.

> [!question]- Check yourself: two minimised objectives, vectors $(15, 9)$, $(11, 10)$, $(12, 12)$, $(11, 7)$, $(7, 18)$. Which are dominated?
> $(11, 7)$ beats $(15, 9)$ and $(12, 12)$ on both objectives, and $(11, 10)$ with a tie on $z_1$. So those three are dominated; $(11, 7)$ and $(7, 18)$ aren't. The October 2023 MAP 2 asked about four of these vectors; its ticked answers were "$(12, 12)$ is dominated" and "$(15, 9)$ is dominated" [EXAMS p249].

**How the MAP asks this:** a 2–2.5 point "which vectors are dominated?" question appeared in four of the eight MAP 2s from 2022 to 2025. A fifth, the October 2024 MAP 2, compared two vectors without saying which objectives are maximised: dominance "cannot be established" [EXAMS p266–271].

*Sources: [W1112 p10–12]*

## 3. Efficient solutions and the dominating cone

Dominance lives in the criterion space. Its partner in the decision space is efficiency: a feasible solution $x$ is **efficient** if its outcome vector is non-dominated. The set of efficient solutions is written $E$. In the example, $E$ is the two edges $x^1$–$x^2$ and $x^2$–$x^3$, and $N$ is their image $z^1$–$z^2$–$z^3$: the green lines in the figure.

To check efficiency in the decision space, look at directions of movement. Write $c^1 = (-3, -1)$ and $c^2 = (1, 2)$ for the coefficients of the two objectives. A direction $d$ doesn't make objective 1 worse when $c^1 \cdot d \ge 0$, and likewise for objective 2. So the **dominating cone** is

$$
C^{\ge} = \{\, d : -3d_1 - d_2 \ge 0 \ \text{and}\ d_1 + 2d_2 \ge 0 \,\},
$$

the directions in which no objective gets worse (the zero direction aside). Its edges are the directions $(-1, 3)$ and $(-2, 1)$, so it points up and to the left.

Place the cone's tip at a solution $\bar x$; the slides call this the **domination set** of $\bar x$. Then $\bar x$ is efficient exactly when its domination set meets $X$ only at $\bar x$. If the cone reaches into $X$, you can move into $X$ along it and improve something without losing anything.

### Worked example: is $x^4 = (2, 0)$ efficient?

Move from $x^4$ half a unit in the direction $(-1, 3)$, to $(1.5, 1.5)$. It's feasible: $1.5 \le 3$ and $3(1.5) - 1.5 = 3 \le 6$. Its outcome is $(-6, 4.5)$, against $z^4 = (-6, 2)$: same $z_1$, better $z_2$. So $x^4$ isn't efficient. From $x^2 = (0, 3)$, though, every cone direction has $d_1 < 0$ and leaves $X$ through the wall $x_1 \ge 0$, so $x^2$ is efficient.

The criterion space has the same test in a simpler shape. For maximised objectives, the vectors that dominate $\bar z$ fill the quadrant up and to the right of it. $\bar z$ is non-dominated when that quadrant holds no other point of $Z$. In the figure, the quadrant at $z^4$ overlaps $Z$, so $z^4$ is dominated.

**What just happened.** Efficient and non-dominated are one idea in two pictures. For a minimised objective, the cone's inequality flips to $\le 0$.

> [!question]- Check yourself: two maximised objectives $z_1 = 3x_1 + x_2$ and $z_2 = x_1 + 2x_2$. Which inequalities define the dominating cone?
> $3x_1 + x_2 \ge 0$ and $x_1 + 2x_2 \ge 0$: neither objective may decrease. That was the ticked option (c) in the October 2023 MAP 2 [EXAMS p249]. With two minimised objectives both become $\le 0$; with the directions not stated there's "not enough information", the answer in the November 2024 re-do [EXAMS p272–276].

**How the MAP asks this:** "which inequalities define the dominating cone?" in three MAP 2s (2023, 2023 re-do, 2024 re-do). Older open papers asked for the efficient set of a small problem drawn by hand, for example [EXAMS p181–185].

*Sources: [W1112 p13–16]*

## 4. The bi-objective simplex method

For a bi-objective linear program, the efficient set is a chain of edges from the optimum of one objective to the optimum of the other (Claude: true for two objectives). The bi-objective simplex method walks that chain: it starts at the optimum of objective 1 and pivots, corner by corner, to the optimum of objective 2.

The tableau is Chapter 4's with two reduced-cost rows. Row $\bar c^1_j$ is the $z_j - c_j$ row computed with objective 1's coefficients, and row $\bar c^2_j$ the same with objective 2's. For a maximisation, a negative entry means bringing that variable in raises that objective.

### Which variable enters?

At the optimum of objective 1, every $\bar c^1_j \ge 0$. A variable with $\bar c^2_j < 0$ would raise $z_2$ and lower $z_1$: one unit of it moves the outcome by $-\bar c^1_j$ in $z_1$ and $-\bar c^2_j$ in $z_2$. So $|\bar c^2_j / \bar c^1_j|$ is the $z_2$ gained per unit of $z_1$ given up.

The rule: among the variables with $\bar c^2_j < 0$, the one with the *largest* ratio $|\bar c^2_j / \bar c^1_j|$ enters. That follows the steepest edge in the criterion space, the next stretch of the non-dominated set; a flatter edge leads to dominated points. The leaving variable comes from the ordinary ratio test. Stop when every $\bar c^2_j \ge 0$: objective 2 is optimal.

### Worked example: the course's example

Add slacks $x_3$ (for $x_2 \le 3$) and $x_4$ (for $3x_1 - x_2 \le 6$). Each objective's value sits at the end of its row.

| Basis | $x_1$ | $x_2$ ↓ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|
| $x_3$ ← | 0 | **(1)** | 1 | 0 | 3 |
| $x_4$ | 3 | −1 | 0 | 1 | 6 |
| $\bar c^1_j$ | 3 | 1 | 0 | 0 | $z_1 = 0$ |
| $\bar c^2_j$ | −1 | −2 | 0 | 0 | $z_2 = 0$ |

Every $\bar c^1_j \ge 0$, so the origin $x^1$ is already optimal for objective 1, with $z^1 = (0, 0)$. Two variables have $\bar c^2_j < 0$, with ratios $1/3$ for $x_1$ and $2/1 = 2$ for $x_2$. So $x_2$ enters. In the ratio test only the $x_3$ row has a positive entry ($3/1 = 3$), so $x_3$ leaves.

Pivot as in Chapter 4. The pivot row stays $(0, 1, 1, 0 \mid 3)$. The $x_4$ row becomes $(3, -1, 0, 1 \mid 6) + (0, 1, 1, 0 \mid 3) = (3, 0, 1, 1 \mid 9)$. Row $\bar c^1$ becomes $(3, 1, 0, 0 \mid 0) - (0, 1, 1, 0 \mid 3) = (3, 0, -1, 0 \mid -3)$, and row $\bar c^2$ becomes $(-1, -2, 0, 0 \mid 0) + 2 \times (0, 1, 1, 0 \mid 3) = (-1, 0, 2, 0 \mid 6)$.

| Basis | $x_1$ ↓ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|
| $x_2$ | 0 | 1 | 1 | 0 | 3 |
| $x_4$ ← | **(3)** | 0 | 1 | 1 | 9 |
| $\bar c^1_j$ | 3 | 0 | −1 | 0 | $z_1 = -3$ |
| $\bar c^2_j$ | −1 | 0 | 2 | 0 | $z_2 = 6$ |

This is $x^2 = (0, 3)$ with $z^2 = (-3, 6)$. Only $x_1$ has $\bar c^2_j < 0$, so it enters; its column's only positive entry is the 3 in the $x_4$ row, so $x_4$ leaves. The new $x_1$ row is $(1, 0, \tfrac13, \tfrac13 \mid 3)$. Row $\bar c^1$ becomes $(3, 0, -1, 0 \mid -3) - 3 \times (1, 0, \tfrac13, \tfrac13 \mid 3) = (0, 0, -2, -1 \mid -12)$, and row $\bar c^2$ becomes $(-1, 0, 2, 0 \mid 6) + (1, 0, \tfrac13, \tfrac13 \mid 3) = (0, 0, \tfrac73, \tfrac13 \mid 9)$.

| Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|
| $x_2$ | 0 | 1 | 1 | 0 | 3 |
| $x_1$ | 1 | 0 | 1/3 | 1/3 | 3 |
| $\bar c^1_j$ | 0 | 0 | −2 | −1 | $z_1 = -12$ |
| $\bar c^2_j$ | 0 | 0 | 7/3 | 1/3 | $z_2 = 9$ |

Every $\bar c^2_j \ge 0$, so $x^3 = (3, 3)$ with $z^3 = (-12, 9)$ is optimal for objective 2. The efficient extreme points are $x^1$, $x^2$, $x^3$, and the efficient set is the two edges joining them.

**What just happened.** In the first move, $x_1$ would have walked to $x^4$, whose outcome $(-6, 2)$ is dominated; the ratio rule picked $x_2$ and stayed on $N$. The common slip is to pick the most negative $\bar c^2_j$ instead of the largest ratio.

> [!question]- Check yourself: at the optimum of objective 1, two candidates have $(\bar c^1_j, \bar c^2_j) = (4, -6)$ and $(1, -2)$. Which enters?
> The second. Its ratio is $2/1 = 2$, against $6/4 = 1.5$, even though the first has the more negative $\bar c^2_j$.

**How the MAP asks this:** the February 2022 exam asked for the entering rule as a multiple-choice question (largest ratio with respect to objective 2) [EXAMS p204–211]. The 2012–2020 papers asked for a full run, like the 2013 final in [[l15-multi-objective-optimisation#Putting it together]].

*Sources: [W1112 p17–18], [MOEX p5–7]*

## 5. The bi-objective network simplex, briefly

The network simplex of [[l12-network-flows|Chapter 12]] extends the same way. Each arc has two costs, each node two potentials $\pi^1_i$ and $\pi^2_i$, and each non-tree arc a pair of reduced costs. Both costs are minimised. Start from the flow that is optimal for cost 1, choose the entering arc by the largest ratio, and do one ordinary iteration.

In the course's example, the flow optimal for cost 1 has outcome $(96, 144)$. Sending one unit round the first candidate arc's cycle changes the two costs by $\langle 4, -6 \rangle$; the second candidate gives $\langle 7, -9 \rangle$. The ratios are $6/4 = 1.5$ and $9/7 \approx 1.29$, so the first arc enters. Its cycle allows $\Delta = 2$ units, so the next non-dominated vector is $(96 + 2 \cdot 4,\ 144 - 2 \cdot 6) = (104, 132)$. Two more iterations reach $(125, 105)$ and $(136, 99)$, the optimum of cost 2.

> [!question]- Check yourself: why not take the second arc, which lowers cost 2 more per unit?
> Per unit of cost 1 given up, it lowers cost 2 by only $9/7$, against $6/4$. The steeper move stays on the non-dominated set.

**How the MAP asks this:** "which arc enters?" in the 2021 exam and the October 2024 MAP 2; the 2012–2019 papers had full 4–7 point runs [EXAMS p13, p186–191, p266–271].

*Sources: [W1112 p19–25]*

## 6. Supported and unsupported non-dominated vectors

With whole-number variables, $Z$ is a set of separate points. Take Chapter 9's knapsack and give each item a second value; maximise both totals with total weight at most 5:

| Item | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Value for $z_1$ | 4 | 1 | 5 | 6 |
| Value for $z_2$ | 5 | 7 | 2 | 1 |
| Weight | 3 | 2 | 1 | 4 |

Nine choices of items fit:

| Items | none | 4 | 3 | 3, 4 | 2 | 2, 3 | 1 | 1, 3 | 1, 2 |
|---|---|---|---|---|---|---|---|---|---|
| Outcome | $z^1 = (0, 0)$ | $z^2 = (6, 1)$ | $z^3 = (5, 2)$ | $z^4 = (11, 3)$ | $z^5 = (1, 7)$ | $z^6 = (6, 9)$ | $z^7 = (4, 5)$ | $z^8 = (9, 7)$ | $z^9 = (5, 12)$ |

Section 2's method gives $N = \{z^4, z^6, z^8, z^9\}$, the red points below.

![[l15-knapsack-criterion-space.svg]]
*Left: the nine outcome vectors of the bi-objective knapsack; red ones are non-dominated, and the orange line bounds the region behind them. Right: the weighted sum of section 7 and the ε levels of section 8. Redrawn from the Weeks 11–12 slides.*

Join the non-dominated points by the shortest outline that bulges outward (up and to the right), then extend it straight left and straight down. Everything on or behind it is the region the slides write $Z^{\le}$. A non-dominated vector *on* its boundary is **supported**. One strictly *inside* is **unsupported**: non-dominated, yet sitting in a dent of the outline.

### The method

1. Order the non-dominated points by $z_1$.
2. For each middle point, draw the segment between its neighbours.
3. If the point lies strictly below that segment (for two maximised objectives), it's unsupported. Remove it and test the rest again.

### Worked example

Test $z^6 = (6, 9)$ against the segment from $z^8 = (9, 7)$ to $z^9 = (5, 12)$. That segment rises 5 over 4 units leftwards, so from $z_1 = 9$ to $z_1 = 6$ it rises $3 \times \tfrac54 = 3.75$, to $7 + 3.75 = 10.75$. Since $9 < 10.75$, $z^6$ is unsupported. Then test $z^8$ against $z^4$–$z^9$: at $z_1 = 9$ that segment is at $3 + 2 \times \tfrac96 = 6$, below 7, so $z^8$ is on the outline. Supported: $z^4$, $z^8$, $z^9$.

**What just happened.** A non-dominated point can hide in a dent. That matters because weighted sums can never find it (section 7).

> [!question]- Check yourself: the October 2023 MAP 2's non-dominated vectors were $(7, 2)$, $(5, 3)$, $(4, 4)$, $(3, 5)$ and $(2, 8)$, both maximised. Which are unsupported?
> The segment from $(7, 2)$ to $(2, 8)$ rises 1.2 per unit leftwards: at $z_1 = 5, 4, 3$ it's at 4.4, 5.6, 6.8, above 3, 4 and 5. So $(5, 3)$, $(4, 4)$ and $(3, 5)$ are unsupported: the ticked option (b) [EXAMS p249].

**How the MAP asks this:** "which vectors are unsupported?" or "which can weighted sums find?" appeared in six of the eight MAP 2s from 2022 to 2025.

*Sources: [W1112 p34, p36–44]*

## 7. Weighted sums and dichotomic search

The simplest approach merges the objectives. Choose weights $\lambda_1, \lambda_2 > 0$ and maximise the **weighted sum** $\lambda_1 z_1 + \lambda_2 z_2$. Its optimum is non-dominated, because a vector that dominated it would have a larger sum.

In the criterion space, vectors with equal weighted sum lie on a straight line. Maximising slides that line outward until it last touches $Z$, like the profit line in [[l03-simplex-method#2. The big idea: walk along the corners|Chapter 3]]. The last point touched is always on the outline, so weighted sums find only supported vectors, whatever the weights.

**Dichotomic search** chooses the weights so that every supported vector gets found:

1. Find the best vector for $z_1$ alone and for $z_2$ alone.
2. For two found vectors $a$ and $b$ with $a_1 > b_1$, set $\lambda_1 = b_2 - a_2$ and $\lambda_2 = a_1 - b_1$. Then $a$ and $b$ have equal weighted sums (Claude's formula for the line through them).
3. Maximise that weighted sum. A vector that beats $a$ and $b$ is a new supported vector between them: repeat step 2 on each side. Otherwise nothing lies between them.

### Worked example: the knapsack

The best $z_1$ is $(11, 3)$ and the best $z_2$ is $(5, 12)$. So $\lambda = (12 - 3,\ 11 - 5) = (9, 6)$, the same as $1.5 z_1 + z_2$. Both ends score $9 \cdot 11 + 6 \cdot 3 = 117$, but $(9, 7)$ scores $81 + 42 = 123$: new. Left side, $(11, 3)$ and $(9, 7)$: weights $(4, 2)$, both score 50, nothing scores more. Right side, $(9, 7)$ and $(5, 12)$: weights $(5, 4)$, both score 73, and $(6, 9)$ only 66. Done: $z^4$, $z^8$, $z^9$ found, the unsupported $z^6$ missed.

### The MAP question: October 2025 MAP 2, question 6a

The figure shows five non-dominated vectors, both maximised: $z^1 = (10, 1)$, $z^2 = (9, 3)$, $z^3 = (6, 6)$, $z^4 = (3, 7)$ and $z^5 = (1, 9)$. Which can weighted sums find? Use section 6's test. $z^2$ against $z^1$–$z^3$: the segment is at 2.25 when $z_1 = 9$, below 3, so supported. $z^3$ against $z^2$–$z^5$: 5.25 at $z_1 = 6$, below 6, supported. $z^4$ against $z^3$–$z^5$: 7.8 at $z_1 = 3$, above 7, unsupported. Answer (c): $z^1$, $z^2$, $z^3$ and $z^5$, the official answer [EXAMS p283, p286].

**What just happened.** Weighted sums are cheap and always give non-dominated vectors, but only supported ones. Typical statements: "combines the objectives into one with weights" is true; "finds unsupported vectors" is false.

> [!question]- Check yourself: why does $1.5z_1 + z_2$ give $(9, 7)$ rather than $(6, 9)$?
> $1.5 \cdot 9 + 7 = 20.5$ against $1.5 \cdot 6 + 9 = 18$. In the figure, the dashed line through $z^8$ passes above $z^6$.

**How the MAP asks this:** weighted-sum statements or "which can it find?" in the October 2023, November 2024 and October 2025 MAP 2s [EXAMS p248, p272–276, p286].

*Sources: [W1112 p45–46]*

## 8. The ε-constraint method

To reach unsupported vectors you need a method that looks into dents. The **ε-constraint method** keeps one objective and turns the other into a constraint: maximise $z_1$ subject to $z_2 \ge \varepsilon$, for a level $\varepsilon$ you choose. The constraint cuts away part of $Z$, and the best $z_1$ among what's left can sit in a dent.

### The method

1. Find the best $z_2$ alone, $z_2^*$. That's where you'll stop.
2. Maximise $z_1$ with no constraint.
3. Set $\varepsilon$ just above the $z_2$ you just found, and maximise $z_1$ subject to $z_2 \ge \varepsilon$.
4. Repeat until the vector found has $z_2 = z_2^*$.

### Worked example: the knapsack

Here $z_2^* = 12$. Without the constraint, the best $z_1$ is $(11, 3)$. With $\varepsilon = 3.5$, the best $z_1$ among the vectors with $z_2 \ge 3.5$ is $(9, 7)$. With $\varepsilon = 7.5$ you get $(6, 9)$, the unsupported one. With $\varepsilon = 9.5$ you get $(5, 12)$, and $z_2 = z_2^*$, so stop. All four non-dominated vectors are found (blue lines in the figure). If two vectors tie on the best $z_1$, the method may return the worse one, so drop any result that turns out dominated.

### The MAP questions

October 2025 MAP 2, question 6b, uses section 7's five vectors. Maximise $z_1$ with $z_2 \ge 5$: $z^3$, $z^4$, $z^5$ are left, and the best $z_1$ is $z^3 = (6, 6)$. Maximise $z_2$ with $z_1 \ge 6$: $z^1$, $z^2$, $z^3$ are left, and the best $z_2$ is again $z^3$. So statements (a) and (c), both naming $z^3$, are correct: the official answer [EXAMS p283, p286]. The November 2025 re-do asked which of the five the method can find: (d), all of them, unsupported $z^4$ included [EXAMS p295, p298].

**What just happened.** Weighted sums slide a line; ε-constraint slides a wall, and a wall can corner a dent point.

> [!question]- Check yourself: in the five-vector figure, maximise $z_1$ subject to $z_2 \ge 6.5$. What do you get?
> Only $z^4 = (3, 7)$ and $z^5 = (1, 9)$ are left, so $z^4$: the unsupported vector weighted sums can't reach.

**How the MAP asks this:** ε-constraint statements appeared in five of the eight MAP 2s from 2022 to 2025, for example "finds supported and unsupported vectors" (true for integer problems).

*Sources: [W1112 p50–52]*

## 9. Achievement functions: aim at a reference point

A decision-maker often thinks in targets: "about 12 on $z_1$ and 13 on $z_2$". Such a target vector is a **reference point** $z^0$; its entries are aspiration levels. An achievement function finds the feasible outcome closest to the target, measured by the largest weighted shortfall.

For objective $\ell$, the shortfall is $z^0_\ell - z_\ell(x)$, weighted by a positive $\lambda_\ell$; $\rho$ is a tiny positive number. The course's achievement function is

$$
\sigma = \max_{\ell} \bigl\{ \lambda_\ell \bigl(z^0_\ell - z_\ell(x)\bigr) \bigr\} \;-\; \rho \sum_{\ell} \bigl(z^0_\ell - z_\ell(x)\bigr),
$$

minimised over the feasible solutions. In words: make the worst weighted shortfall as small as possible; the $\rho$ term only breaks ties. The re-do puts the weights inside the sum too [EXAMS p298].

Two properties make it useful: its optimum is always efficient, and every efficient solution, unsupported ones included, is optimal for some choice of $z^0$ and $\lambda$. To solve it as a linear model, replace the max by a variable $\alpha \ge \lambda_\ell(z^0_\ell - z_\ell(x))$ for every $\ell$: the "largest of" trick of [[l08-modelling-tricks#6. "The largest of" and "the smallest of"|Chapter 8]] (Claude).

### Worked example: the November 2025 MAP 2 re-do, question 6b

Use section 7's five vectors with $z^0 = (10, 10)$, $\lambda_1 = \lambda_2 = 0.5$ and $\rho = 0.001$:

| Vector | $0.5(10 - z_1)$ | $0.5(10 - z_2)$ | Larger |
|---|---|---|---|
| $z^1 = (10, 1)$ | 0 | 4.5 | 4.5 |
| $z^2 = (9, 3)$ | 0.5 | 3.5 | 3.5 |
| $z^3 = (6, 6)$ | 2 | 2 | **2** |
| $z^4 = (3, 7)$ | 3.5 | 1.5 | 3.5 |
| $z^5 = (1, 9)$ | 4.5 | 0.5 | 4.5 |

The smallest is $z^3$'s 2, and the $\rho$ term moves each value by less than 0.01. Answer (c), $z^3$: the official answer [EXAMS p295, p298].

> [!tip] Claude's take: the sign of the $\rho$ term
> The 2012 paper *adds* the tie-breaking term, $+\rho\sum\lambda_\ell(z^0_\ell - z_\ell)$ [EXAMS p14–15], and so do textbooks (Claude): among ties, the smaller shortfalls should win. The current slides and the 2025 re-do subtract it, which breaks ties the wrong way. Because $\rho$ is tiny, the sign has never changed a MAP answer: compute the max part and you're done.

> [!question]- Check yourself: same five vectors and $z^0$, but $\lambda = (0.8, 0.2)$. Which vector wins?
> The larger weighted shortfalls are 1.8, 1.4, 3.2, 5.6 and 7.2 for $z^1$ to $z^5$. So $z^2$ wins: a heavy weight on objective 1 pulls the answer towards high $z_1$ (Claude's example).

**How the MAP asks this:** the November 2025 re-do above. The 2012–2020 papers asked, as an open question, to explain the function, linearise it and state its two properties [EXAMS p14–15], [MOEX p7].

*Sources: [W1112 p47–49]*

## 10. Bi-objective knapsack: dynamic programming with several labels

This is the most mechanical multi-objective MAP question. The network is the one from [[l09-knapsack-and-dynamic-programming#2. Dynamic programming: merge choices that look the same|Chapter 9]]: state $j^k$ means "items 1 to $j$ decided, $k$ units used". A take arc now carries the item's *pair* of values, and a skip arc carries $(0, 0)$.

With one objective, each state kept the single best label. With two there's usually no single best, so each state keeps **every non-dominated label** $[\text{predecessor}, (z_1, z_2)]$. Labels dominated *at the same state* are dropped. That's safe because two partial choices at the same state have the same future, so the dominated one can never catch up (Claude).

### The method

1. Give $s$ the label $[-, (0, 0)]$.
2. Layer by layer, for each state take every label of every node with an arc into it, plus the arc's pair.
3. Cross out any candidate that another candidate dominates. The rest are the state's labels.
4. At $t$, collect the last layer's labels and remove the dominated ones. What's left is $N$.

### Worked example: the knapsack of section 6

States with one arc in get one label: for example $1^3$ gets $[s, (4, 5)]$, $2^2$ gets $[1^0, (1, 7)]$, $2^3$ gets $[1^3, (4, 5)]$ and $3^4$ gets $[2^3, (9, 7)]$. The interesting states have two arcs in:

| State | Candidates | Labels kept |
|---|---|---|
| $3^3$ | from $2^2$ taking item 3: $(1, 7) + (5, 2) = (6, 9)$; from $2^3$ skipping: $(4, 5)$ | $[2^2, (6, 9)]$; $(4, 5)$ is dominated |
| $4^4$ | from $3^0$ taking item 4: $(0, 0) + (6, 1) = (6, 1)$; from $3^4$ skipping: $(9, 7)$ | $[3^4, (9, 7)]$ |
| $4^5$ | from $3^1$ taking item 4: $(5, 2) + (6, 1) = (11, 3)$; from $3^5$ skipping: $(5, 12)$ | both: $[3^1, (11, 3)]$ and $[3^5, (5, 12)]$ |

At $t$ the candidates are $(0, 0)$, $(5, 2)$, $(1, 7)$, $(6, 9)$, $(9, 7)$, $(11, 3)$ and $(5, 12)$. Removing the dominated ones leaves $(11, 3)$, $(9, 7)$, $(6, 9)$ and $(5, 12)$: exactly $N$.

### The MAP question, twice

**October 2025 MAP 2, question 7.** Maximise $7x_1 + 6x_2 + 5x_3 + 4x_4$ and $4x_1 + 8x_2 + 7x_3 + x_4$, weights $3, 3, 2, 2$, capacity 6. What are the labels of $4^2$? From $3^0$, taking item 4 gives $(0, 0) + (4, 1) = (4, 1)$. From $3^2$, skipping, you inherit $3^2$'s label, which is $2^0$ plus item 3: $(5, 7)$. Since $(5, 7)$ dominates $(4, 1)$, only $[3^2, (5, 7)]$ stays. Answer (c), the official answer [EXAMS p283, p287].

**November 2025 re-do, question 7.** Maximise $2x_1 + 3x_2 + 4x_3 + 7x_4$ and $10x_1 + 2x_2 + 5x_3 + 6x_4$, same weights and capacity. What are the labels of $3^3$? Only the skip arc from $2^3$ enters, so $3^3$ copies $2^3$'s labels. $2^3$ has two arcs in: from $1^3$ skipping (item 1 taken: $(2, 10)$) and from $1^0$ taking item 2: $(3, 2)$. Neither dominates the other, so both stay: $[2^3, (2, 10)]$ and $[2^3, (3, 2)]$, answers (a) and (b), the official answer [EXAMS p295, p299].

**What just happened.** It's Chapter 9's labelling with pairs, plus crossing out dominated pairs at each state. The traps are opposite: keeping a dominated label (2025, where (b) was the bait) and dropping a non-dominated one (the re-do, where both stay).

> [!question]- Check yourself: in the October 2025 instance, what are the labels of $2^3$?
> From $1^0$ taking item 2: $(6, 8)$. From $1^3$ skipping: item 1's $(7, 4)$. Neither dominates, so both stay: $[1^0, (6, 8)]$ and $[1^3, (7, 4)]$ (Claude's calculation).

**How the MAP asks this:** a 1.5–2.5 point "labels of state $j^k$" question in four of the eight MAP 2s from 2022 to 2025, on a network drawn for you.

*Sources: [W1112 p34–35]*

## 11. Bi-objective shortest paths, briefly

The same idea works for shortest paths with two costs to minimise. Each node keeps every non-dominated label [predecessor, $(d_1, d_2)$]: extend every label along every arc out of its node, and cross out labels dominated at the same node. In the label-setting version, the label made permanent next is the lexicographic minimum (smallest $d_1$, ties by $d_2$), the ticked answer in the October 2024 MAP 2 [EXAMS p266–271].

The course's example has arcs $(1, 2)$ with costs $(3, 3)$, $(1, 3)$ with $(9, 1)$, $(2, 3)$ with $(2, 6)$, $(2, 4)$ with $(4, 3)$, $(3, 4)$ with $(1, 2)$, $(3, 5)$ with $(2, 9)$ and $(4, 5)$ with $(5, 6)$:

| Node | Candidate labels | Kept |
|---|---|---|
| 2 | $[1, (3, 3)]$ | $[1, (3, 3)]$ |
| 3 | $[1, (9, 1)]$; $[2, (3 + 2, 3 + 6)] = [2, (5, 9)]$ | both |
| 4 | $[2, (7, 6)]$; from $(9, 1)$: $[3, (10, 3)]$; from $(5, 9)$: $[3, (6, 11)]$ | all three |
| 5 | from node 3: $[3, (11, 10)]$, $[3, (7, 18)]$; from node 4: $[4, (12, 12)]$, $[4, (15, 9)]$, $[4, (11, 17)]$ | $[3, (11, 10)]$, $[3, (7, 18)]$, $[4, (15, 9)]$ |

At node 5, $(11, 10)$ dominates $(12, 12)$ and $(11, 17)$. So there are three efficient paths: 1–3–5 with $(11, 10)$, 1–2–3–5 with $(7, 18)$, and 1–3–4–5 with $(15, 9)$; follow the predecessors back to read them off.

**How the MAP asks this:** once in the MAPs (the label-setting rule, October 2024); the 2013–2017 papers asked for all efficient paths by hand, sometimes with three or four costs [EXAMS p28, p45].

*Sources: [W1112 p53]*

## Putting it together

The older papers asked for a full bi-objective simplex run. January 2013 final, Part B, question 3.1 (2 of 10 points): maximise $z_1 = x_1 + x_2$ and $z_2 = x_1 + 4x_2$ subject to $3x_1 + 4x_2 \le 60$, $x_1 + 3x_2 \le 30$ and $x_1, x_2 \ge 0$. Find all efficient solutions and non-dominated vectors with the bi-objective simplex method, starting from the optimum of $z_1$.

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p27]*
>
> Add slacks $x_3$ and $x_4$. **Step 1, optimise $z_1$.** $x_1$ and $x_2$ tie at $\bar c^1_j = -1$; the official answer takes $x_1$. Ratios $60/3 = 20$ and $30/1 = 30$, so $x_3$ leaves.
>
> | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
> |---|---|---|---|---|---|
> | $x_1$ | 1 | 4/3 | 1/3 | 0 | 20 |
> | $x_4$ ← | 0 | **(5/3)** | −1/3 | 1 | 10 |
> | $\bar c^1_j$ | 0 | 1/3 | 1/3 | 0 | $z_1 = 20$ |
> | $\bar c^2_j$ | 0 | −8/3 | 1/3 | 0 | $z_2 = 20$ |
>
> All $\bar c^1_j \ge 0$: $x = (20, 0)$ is optimal for $z_1$, outcome $(20, 20)$. **Step 2.** Only $x_2$ has $\bar c^2_j < 0$, so it enters. Ratios $20 / \tfrac43 = 15$ and $10 / \tfrac53 = 6$: $x_4$ leaves.
>
> | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
> |---|---|---|---|---|---|
> | $x_1$ ← | 1 | 0 | **(3/5)** | −4/5 | 12 |
> | $x_2$ | 0 | 1 | −1/5 | 3/5 | 6 |
> | $\bar c^1_j$ | 0 | 0 | 2/5 | −1/5 | $z_1 = 18$ |
> | $\bar c^2_j$ | 0 | 0 | −1/5 | 8/5 | $z_2 = 36$ |
>
> Now $x = (12, 6)$, outcome $(18, 36)$. **Step 3.** Only $x_3$ has $\bar c^2_j < 0$, so it enters ($x_4$ would lead back towards the $z_1$ optimum). Only the $x_1$ row has a positive entry, $12 / \tfrac35 = 20$, so $x_1$ leaves.
>
> | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
> |---|---|---|---|---|---|
> | $x_3$ | 5/3 | 0 | 1 | −4/3 | 20 |
> | $x_2$ | 1/3 | 1 | 0 | 1/3 | 10 |
> | $\bar c^1_j$ | −2/3 | 0 | 0 | 1/3 | $z_1 = 10$ |
> | $\bar c^2_j$ | 1/3 | 0 | 0 | 4/3 | $z_2 = 40$ |
>
> All $\bar c^2_j \ge 0$: $x = (0, 10)$ is optimal for $z_2$, outcome $(10, 40)$. **Result:** the efficient extreme points are $(20, 0)$, $(12, 6)$ and $(0, 10)$, and $E$ is the two edges joining them in that order. $N$ is the two segments from $(20, 20)$ to $(18, 36)$ to $(10, 40)$ (Claude: the key gives the tableaux; this summary reads them off).

## Key takeaways

- With several objectives, "optimal" becomes "non-dominated" (criterion space) or "efficient" (decision space). Check each objective's direction first; one strict win plus ties is enough to dominate.
- A non-dominated vector is supported if it lies on the outer outline of the points, unsupported if it sits in a dent.
- Weighted sums find only supported vectors. The ε-constraint method and achievement functions can find unsupported ones too.
- The bi-objective simplex starts at the optimum of objective 1 and enters the variable with the largest $|\bar c^2_j / \bar c^1_j|$ among those with $\bar c^2_j < 0$, until objective 2 is optimal. The network version uses the same ratio.
- In knapsack and shortest-path labelling, each node keeps all its non-dominated labels and crosses out the dominated ones.

## Words to know

| Term | Meaning |
|---|---|
| decision space | The space of the decision variables, where the feasible region $X$ lives |
| criterion space | The space with one axis per objective, where the outcome vectors $Z$ live |
| outcome vector | The vector of objective values $(z_1(x), z_2(x))$ of a solution (also: criterion vector) |
| dominates | At least as good in every objective and strictly better in at least one |
| strongly dominates | Strictly better in every objective |
| non-dominated | An outcome vector that no other feasible vector dominates; together they form $N$ |
| efficient | A feasible solution whose outcome vector is non-dominated; together they form $E$ |
| dominating cone | The directions in which no objective gets worse ($c^\ell \cdot d \ge 0$ for maximised objectives) |
| domination set | The dominating cone with its tip at a solution; the solution is efficient if it meets $X$ only there |
| supported | A non-dominated vector on the boundary of the region behind the non-dominated points |
| unsupported | A non-dominated vector strictly inside that region, in a dent of the outline |
| weighted sum | One objective $\lambda_1 z_1 + \lambda_2 z_2$ with positive weights; finds only supported vectors |
| dichotomic search | Choosing each new weighted sum from the line through two vectors already found |
| ε-constraint method | Optimise one objective with a lower bound $\varepsilon$ on the other, raising $\varepsilon$ step by step |
| reference point | A target vector $z^0$ of aspiration levels, used by an achievement function |
| every non-dominated label | In bi-objective labelling, a node keeps all labels that no other label at that node dominates |

## What to skip

- **The formal set notation:** the convex-hull formula, $Z^{\le} = \operatorname{conv}(N \oplus K^{\le})$, its boundary and interior. The picture and section 6's segment test are all the MAPs need.
- **Supported non-extreme vectors:** points on a straight stretch of the outline. The slides' only example, $(10, 5)$, isn't feasible, and no paper checked asks about them.
- **The full network example:** iterations 2–4 with all potentials. Only the entering rule has been asked since 2021.
- **The literature slides and the bibliography.**

## Practice

- **The 2025 MAP 2 groups (7.5 points each), all worked above.** [[map2-2025-10-20#Q5|October 2025]]: Q5 in section 2, Q6a in section 7, Q6b in section 8, Q7 in section 10. [[map2-redo-2025-11-05#Q5|November 2025 re-do]]: Q5 in section 2, Q6a in section 8, Q6b in section 9, Q7 in section 10.
- **October 2023 MAP 2, II.1–II.4:** [EXAMS p248–249] weighted-sum statements (ticked: it combines the objectives with weights; it finds supported vectors), then the check questions of sections 3, 2 and 6. All four on [[map2-2023-10-25#II.1|the paper's page]].
- **The other 2022–2024 MAP 2s:** they repeat these types plus knapsack labels [EXAMS p218–223, p230–235, p251–255, p266–276]. Paper pages: [[map2-2022-10-31#III.1|October 2022]] (III.1–III.3), [[map2-redo-2022-11-14#III.1|November 2022 re-do]] (III.1–III.2), [[map2-redo-2023-11-06#II.1|November 2023 re-do]] (II.1–II.3), [[map2-2024-10-22#III.1|October 2024]] (III.1–III.4) and [[map2-redo-2024-11-06#III.1|November 2024 re-do]] (III.1–III.2).
- **The 2021 and 2022 exams (statements):** [[final-2021-11-25#IV.1|November 2021]] IV.1–IV.2 (sections 5 and 8) and [[final-2022-02-23#IV.1|February 2022]] IV.1–IV.2 (sections 4 and 9).
- **Exercises 12–16 (no official solutions):** efficient solutions of three bi-objective knapsacks, their criterion-space picture, their dynamic programming, then weights and ε-constraint runs for two bi-objective LPs [EXR p8].
- **Older open questions with official answers:** the 2013 final in [[l15-multi-objective-optimisation#Putting it together]]; another bi-objective simplex run starting from $z_2$ [MOEX p6–7]; efficient sets of bi-objective LPs drawn by hand [MOEX p1–4]; bi-objective network simplex runs [MOEX p8–12].

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. Decision and criterion space | W1112 p5–9 |
| 2. Dominance | W1112 p10–12 |
| 3. Efficiency and the dominating cone | W1112 p13–16 |
| 4. Bi-objective simplex | W1112 p17–18 · MOEX p5–7 |
| 5. Bi-objective network simplex | W1112 p19–25 · MOEX p8–12 |
| 6. Supported and unsupported | W1112 p34, p36–44 |
| 7. Weighted sums | W1112 p45–46 |
| 8. ε-constraint | W1112 p50–52 |
| 9. Achievement functions | W1112 p47–49 |
| 10. Knapsack labels | W1112 p34–35 |
| 11. Shortest paths | W1112 p53 |
| Skipped (see What to skip) | W1112 p1–4, p26–33, p54–55; the formal notation on p37–41 and p44 |
