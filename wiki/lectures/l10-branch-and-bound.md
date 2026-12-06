---
title: "Chapter 10 · Branch-and-bound"
type: lecture
chapter: 10
sources: [W78, EXR, EXAMS]
map: 1
tier: must
hours: 3
topics: []
tags: [lecture, integer-programming, branch-and-bound]
updated: 2026-12-05
---

> [!abstract] In this chapter
> **Branch-and-bound** solves an integer program exactly with nothing but LPs: solve the problem without the whole-number rule, split it on a fractional variable, and throw away every piece that can't win. Seven of the eight MAP 1s since 2022 ask what happens to one subproblem of a tree, for 2.5–4 points; older papers ask for the whole tree, drawn. MAP 1. Time: about 3 hours.

## Before you start

- **[[l02-lp-models-and-graphical-method#7. Finding the optimum by sliding the objective line|Chapter 2, sections 5–7]]: solving a two-variable LP by drawing it.** Every subproblem in this chapter is solved that way.
- **[[l07-building-milp-models#1. A recipe for any model|Chapter 7, section 1]]: integer programs.** In particular, the chain $X_B \subseteq X_I \subseteq X_M \subseteq X$: adding integer requirements can only shrink the feasible set.
- **[[l09-knapsack-and-dynamic-programming#1. Listing every choice: the enumeration tree|Chapter 9, section 1]]: the enumeration tree.** Branch-and-bound grows the same kind of tree and prunes it with more rules.

## What you'll be able to do

- Solve the LP relaxation of a two-variable integer program and say what its value tells you about the integer optimum.
- Branch on a fractional variable and solve both subproblems graphically.
- Prune subproblems by infeasibility, integrality and bound, and choose the next one by best bound.
- Answer the MAP's "what happens if we solve this subproblem next?" questions from a drawn tree state.
- Run branch-and-bound on a small knapsack, using the value-to-weight ratio for each relaxation.

## 1. The LP relaxation: an optimistic bound

You can solve LPs, by drawing or with the simplex method. But integer programs want whole numbers, and the simplex method knows nothing about whole numbers. This chapter uses the tool you have on the problem you've got.

Here is the course's example, a pure integer program (Chapter 7: every variable must be a whole number):

$$
\begin{aligned}
\max\ z = {} & 2x_1 + x_2\\
\text{subject to } & 3x_1 - 5x_2 \le 0\\
& 3x_1 + 5x_2 \le 15\\
& x_1, x_2 \ge 0 \text{ and integer.}
\end{aligned}
$$

Drop the words "and integer" and you get an ordinary LP, the **LP relaxation**: the same objective and constraints, with fractional values allowed. Its feasible set, written $X$, is the orange triangle below. The integer program's feasible set $X_I$ is just the six black dots inside it.

![[l10-relaxation.svg]]
*The course's example. Orange: the LP relaxation's feasible region $X$. Black dots: the six integer points, $X_I$. The LP optimum (2.5, 1.5) is circled; the red crosses are its four roundings, and the green dot is the true integer optimum. Dashed and dotted lines: the objective at $z = 6.5$ and $z = 4$. Redrawn from the Weeks 7–8 slides.*

### Solving the relaxation

The region is a triangle with corners $(0, 0)$, $(0, 3)$ and the crossing of the two lines. Adding the two constraints as equations gives $6x_1 = 15$, so $x_1 = 2.5$, and then $5x_2 = 15 - 7.5$, so $x_2 = 1.5$. The objective at the three corners is 0, 3 and $2(2.5) + 1.5 = 6.5$. So the LP optimum is $(2.5, 1.5)$ with $z = 6.5$.

### Why the relaxation's value is a bound

Every integer point is also a point of the LP region: $X_I \subseteq X$. So the LP maximises over *more* points than the integer program, and its best value can only be at least as high. The integer optimum is therefore at most 6.5. A number that the optimum can't exceed is an **upper bound**.

There's a bonus here. The objective $2x_1 + x_2$ has whole-number coefficients, so at any integer point $z$ is a whole number. A whole number that is at most 6.5 is at most 6. So the integer optimum is at most 6, a slightly tighter bound.

Two more facts follow at once. If the LP optimum happens to be an integer point, it is the integer optimum, since nothing in $X_I$ can beat it. And for a *minimisation*, everything flips: the relaxation's value is a lower bound, and you round it *up*.

**What just happened.** Relaxing gives an easy problem whose answer is optimistic, never pessimistic. The common slip is the direction: for a max the relaxation bounds from above, for a min from below.

> [!question]- Check yourself: the 2022 MAP 1 problem
> Maximise $x_1 + 8x_2$ subject to $2x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 3$, $x_1, x_2$ non-negative integers. Its LP relaxation has optimum $(0, \tfrac32)$ with $z = 12$. What does that say about the integer optimum?
>
> *Answer:* it is at most 12. (It's in fact 9, at $(1, 1)$; the Practice section has the tree.)

**How the MAP asks this:** every MAP tree question starts from the relaxation's optimum. Reading it off the drawing is its own question, the one in [[l02-lp-models-and-graphical-method#7. Finding the optimum by sliding the objective line|Chapter 2, section 7]].

*Sources: [W78 p6–8, p10–12, p21]*

## 2. Why rounding fails, and why listing is too slow

The obvious idea is to round $(2.5, 1.5)$ to a nearby integer point. There are four candidates, and every one of them is infeasible:

| Rounded point | $3x_1 - 5x_2 \le 0$? | $3x_1 + 5x_2 \le 15$? | Feasible? |
|---|---|---|---|
| (2, 1) | $6 - 5 = 1$: no | $11$: yes | no |
| (2, 2) | $-4$: yes | $16$: no | no |
| (3, 1) | $4$: no | $14$: yes | no |
| (3, 2) | $-1$: yes | $19$: no | no |

The red crosses in the figure show why: the LP optimum sits at the tip of a narrow corner, and all its neighbours fall outside. Worse, the true integer optimum $(1, 2)$ isn't even next to it. Rounding can give an infeasible point, or a feasible but poor one, so it's never a method.

The other obvious idea is to list every integer point and compare, which the course calls **explicit enumeration**. Here there are only six points: $(0,0)$, $(0,1)$, $(0,2)$, $(0,3)$, $(1,1)$ and $(1,2)$, with values 0, 1, 2, 3, 3 and 4. So the optimum is $(1, 2)$ with $z = 4$. But with 20 variables that each range over 0–9, there are $10^{20}$ points to list. That's hopeless.

Branch-and-bound sits in between. It is **implicit enumeration**: it considers every integer point, but mostly in large groups that it rules out with one LP each, without ever listing them.

> [!question]- Check yourself: the 2024 MAP 1 problem
> Maximise $3x_1 + 2x_2$ subject to $2x_1 + x_2 \le 6$ and $2x_1 + 3x_2 \le 9$, integers. The LP optimum is $(\tfrac94, \tfrac32)$. Is rounding to the nearest integer point, $(2, 2)$, feasible?
>
> *Answer:* no. $2(2) + 2 = 6$ fits, but $2(2) + 3(2) = 10 > 9$. The integer optimum turns out to be $(3, 0)$ with $z = 9$.

**How the MAP asks this:** not directly. It's the reason the rest of the chapter exists.

*Sources: [W78 p9, p13–16]*

## 3. Branching: split where no integer point lives

At the LP optimum, $x_1 = 2.5$. No integer point has $x_1$ strictly between 2 and 3, so you can delete that whole strip without losing a single integer solution. What's left falls into two separate pieces:

- **P2:** the original problem plus $x_1 \le 2$;
- **P3:** the original problem plus $x_1 \ge 3$.

This step is **branching**. Each piece is a **subproblem**: the original problem with some extra bounds on the variables. Every integer point lies in exactly one of P2 and P3, but the troublesome point $(2.5, 1.5)$ lies in neither.

In general, if a variable has the fractional value $v$ in a subproblem's LP optimum, the two children add $x_j \le \lfloor v \rfloor$ and $x_j \ge \lceil v \rceil$. Here $\lfloor v \rfloor$ ("floor") is $v$ rounded down and $\lceil v \rceil$ ("ceiling") is $v$ rounded up, so for $v = 2.5$ they are 2 and 3.

![[l10-branch-x1.svg]]
*Branching on $x_1 = 2.5$. The pale red strip $2 < x_1 < 3$ is cut away; it holds no integer point. P2 (orange) keeps the left part; P3, right of the green line, contains no point of the region at all. Redrawn from the Weeks 7–8 slides.*

### Solving the two subproblems

Each subproblem is an LP, so you solve it like any other: draw the new line, keep the part of the parent's region on the right side, slide the objective line.

- **P2 ($x_1 \le 2$):** the region loses its tip. The objective $2x_1 + x_2$ favours large $x_1$, so the sliding line last touches the corner where $x_1 = 2$ meets $3x_1 + 5x_2 = 15$. There $5x_2 = 15 - 6 = 9$, so $x_2 = 1.8$. P2's optimum is $(2, 1.8)$ with $z = 4 + 1.8 = 5.8$.
- **P3 ($x_1 \ge 3$):** the first constraint then needs $5x_2 \ge 3x_1 \ge 9$, so $x_2 \ge 1.8$. But then $3x_1 + 5x_2 \ge 9 + 9 = 18 > 15$. No point satisfies everything, so P3 is infeasible. In the picture, the region never reaches $x_1 = 3$.

Draw this as a tree: the original problem P1 is the root, and each branching adds two children, with the added constraint written on each edge. That tree is the **branch-and-bound tree**. It's the enumeration tree of Chapter 9, except that each level splits on a range of values rather than on "in or out".

```mermaid
flowchart TD
  brP1["P1 (root)<br/>(2.5, 1.5), z = 6.5"]
  brP2["P2<br/>(2, 1.8), z = 5.8"]
  brP3["P3<br/>no solution"]
  brP1 -->|"x₁ ≤ 2"| brP2
  brP1 -->|"x₁ ≥ 3"| brP3
```

**What just happened.** One fractional value told you where to cut: between its floor and its ceiling. The two children cover every integer point of the parent, so nothing is lost. The common slip is to forget that a child keeps all of its parent's constraints, including earlier branching bounds.

> [!question]- Check yourself: the 2024 MAP 1 re-do problem
> Maximise $2x_1 + 5x_2$ subject to $2x_1 + 3x_2 \le 6$ and $x_1 - x_2 \ge -1$, integers. The root's LP optimum is $(\tfrac35, \tfrac85)$. Someone branches on $x_2$ with the children $x_2 \le 0$ and $x_2 \ge 2$. What's wrong?
>
> *Answer:* $x_2 = \tfrac85 = 1.6$, so the children must be $x_2 \le 1$ and $x_2 \ge 2$. With $x_2 \le 0$, the integer points with $x_2 = 1$ fall in neither child, and one of them, $(1, 1)$ with $z = 7$, is the integer optimum. The official answer to that MAP question was "it doesn't make sense to branch on $x_2 \le 0$" [EXAMS p265].

**How the MAP asks this:** the MAPs name a branching constraint, sometimes a wrong one as in the check question, and ask what happens to that subproblem. Section 7 works through the 2025 papers.

*Sources: [W78 p17–19]*

## 4. Bounds and the three ways a subproblem dies

Branching alone would grow a tree as big as the list of all integer points. The second half of the name, *bound*, is what keeps it small. It needs two numbers.

- **A bound per subproblem.** A subproblem's LP value is an upper bound on every integer solution inside it (section 1). The course writes it $z^{UB}$, rounded down when the objective has whole-number coefficients. So P1 gets $z^{UB} = 6$ and P2 gets $z^{UB} = 5$.
- **The best integer solution so far.** Once branching produces an integer point, you keep the best one found yet: the **incumbent**. Its value, written $z^{LB}$, is a **lower bound** on the optimum, since the optimum can only be as good or better. Before any integer point is found, $z^{LB} = -\infty$.

Now a subproblem can be discarded for good, or pruned, for one of three reasons. **Pruning** means removing a subproblem from the tree without branching it further. The course's three rules:

1. **Pruning by infeasibility:** the subproblem's LP has no solution, so it contains no integer solution either. P3 is pruned this way.
2. **Pruning by integrality:** the subproblem's LP optimum is already an integer point. It's the best integer point in that subproblem, so there's nothing left to split. If it beats the incumbent, it becomes the new incumbent.
3. **Pruning by bound:** $z^{UB} \le z^{LB}$. Nothing in the subproblem can beat the incumbent, so there is no point in looking inside. (The slides first word this rule as "lower than", but their algorithm, and every tree here, prunes on a tie too. [[l10-branch-and-bound#Putting it together]] says when a tie matters.)

A subproblem that survives all three rules is an **active subproblem**: it waits in a list to be branched later.

### The node box

The slides and the exams draw each subproblem as a box with five lines: $z^{UB}$ and $z^{LB}$ (the incumbent's value when the node is solved), in either order, then $z$, $x_1$ and $x_2$ (the LP optimum). Here are the first three nodes of the course's example:

| Node | Added constraint | $z^{LB}$ | $z^{UB}$ | LP optimum | Fate |
|---|---|---|---|---|---|
| P1 | (root) | $-\infty$ | 6 | $(2.5, 1.5)$, $z = 6.5$ | branch on $x_1$ |
| P2 | $x_1 \le 2$ | $-\infty$ | 5 | $(2, 1.8)$, $z = 5.8$ | active |
| P3 | $x_1 \ge 3$ | $-\infty$ | — | no solution | pruned: infeasible |

> [!tip] Claude's take: when to round the bound
> Rounding $z^{UB}$ down is valid only if every objective coefficient is a whole number (then $z$ is whole at every integer point). The MAPs are inconsistent about doing it: the 2023 MAP 1 re-do writes $z^{UB} = \tfrac{44}{3}$ unrounded, while the 2025 MAP 1 rounds and needs it for the answer (section 7). So round whenever it's valid, and say so in an open question. For a minimisation, round up.

**What just happened.** Each node carries an optimistic value ($z^{UB}$) and the tree carries a guaranteed one ($z^{LB}$). When the optimistic value of a node can't beat the guaranteed one, the node dies. The common slip is mixing up the two names: $z^{UB}$ belongs to a node, $z^{LB}$ to the whole tree.

> [!question] Exam-style question (2022 MAP 1, question II.3b, 2.5 points)
> For the problem of section 1's check question (maximise $x_1 + 8x_2$ with $2x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 3$, integers), fill in the root node P1 of the branch-and-bound tree: $z_{LB}$, $z^1_{UB}$, $z$, $x_1$ and $x_2$.
>
> *Source: [EXAMS p216]*

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p216]*
>
> $z_{LB} = -\infty$, $z^1_{UB} = 12$, $z = 12$, $x_1 = 0$, $x_2 = \tfrac32$. The MAP writes the incumbent as $z_{LB}$ and node $i$'s bound as $z^i_{UB}$; it's the same notation with the labels moved. *Why (Claude):* no integer point is known yet, so $z_{LB} = -\infty$. The LP optimum is the corner $(0, \tfrac32)$ where $x_1 + 2x_2 = 3$ meets the $x_2$-axis, and its value $8 \times \tfrac32 = 12$ is already whole.

**How the MAP asks this:** besides this root box, every tree-state question shows boxes like these, so read them fluently.

*Sources: [W78 p17, p21–22, p28]*

## 5. Best bound, the full tree, and the algorithm

After P1 is branched, P2 is the only active subproblem. Later there will be several, and you need a rule for which one to branch next. The papers always ask for the **best-bound rule**: branch the active subproblem with the best $z^{UB}$ (the highest for a maximisation, the lowest for a minimisation). It goes where the best integer solutions might still hide.

Here is the course's example to the end. Every LP optimum is found by sliding the objective line, as for P2; the reasons are in brackets.

1. **Branch P2 on $x_2 = 1.8$.** P4 adds $x_2 \le 1$: on the line $x_2 = 1$, the first constraint allows $x_1 \le \tfrac53$, so P4's optimum is $(\tfrac53, 1)$ with $z = \tfrac{13}{3} \approx 4.33$ and $z^{UB} = 4$. P5 adds $x_2 \ge 2$: on $x_2 = 2$, the second constraint allows $x_1 \le \tfrac53$, so $(\tfrac53, 2)$ with $z = \tfrac{16}{3} \approx 5.33$ and $z^{UB} = 5$.
2. **Best bound picks P5 (5 beats 4).** Branch on $x_1 = \tfrac53$. P6 adds $x_1 \le 1$: on $x_1 = 1$, the second constraint allows $x_2 \le \tfrac{12}{5}$, so $(1, 2.4)$ with $z = 4.4$ and $z^{UB} = 4$. P7 adds $x_1 \ge 2$: together with P2's $x_1 \le 2$ that forces $x_1 = 2$, and then $x_2 \le 1.8$ contradicts $x_2 \ge 2$. Infeasible.
3. **P4 and P6 tie at $z^{UB} = 4$.** The slides take P6, whose unrounded value 4.4 is the higher one. Branch on $x_2 = 2.4$. P8 adds $x_2 \le 2$: with $x_1 \le 1$ and $x_2 \ge 2$, the best point is $(1, 2)$, $z = 4$. It's integer, so it becomes the incumbent: $z^{LB} = 4$. P9 adds $x_2 \ge 3$: only $(0, 3)$ fits, $z = 3$, integer but worse.
4. **P4 is pruned by bound:** $z^{UB} = 4 \le z^{LB} = 4$. No active subproblem is left, so the incumbent $(1, 2)$ with $z = 4$ is optimal. That matches explicit enumeration.

![[l10-branch-x2.svg]]
*Left: P2 split at $x_2 = 1.8$ into P4 (orange) and P5 (purple). Right: P5 split at $x_1 = \tfrac53$; P6 (dark purple) holds the integer optimum (1, 2) found at P8. Redrawn from the Weeks 7–8 slides.*

```mermaid
flowchart TD
  slP1["P1 · root<br/>(2.5, 1.5), z = 6.5<br/>zUB = 6"]
  slP2["P2<br/>(2, 1.8), z = 5.8<br/>zUB = 5"]
  slP3["P3<br/>no solution<br/>pruned: infeasible"]
  slP4["P4<br/>(5/3, 1), z = 13/3<br/>zUB = 4<br/>pruned: bound (4 ≤ zLB = 4)"]
  slP5["P5<br/>(5/3, 2), z = 16/3<br/>zUB = 5"]
  slP6["P6<br/>(1, 2.4), z = 4.4<br/>zUB = 4"]
  slP7["P7<br/>no solution<br/>pruned: infeasible"]
  slP8["P8<br/>(1, 2), z = 4<br/>integer: incumbent, zLB = 4"]
  slP9["P9<br/>(0, 3), z = 3<br/>integer, worse: pruned"]
  slP1 -->|"x₁ ≤ 2"| slP2
  slP1 -->|"x₁ ≥ 3"| slP3
  slP2 -->|"x₂ ≤ 1"| slP4
  slP2 -->|"x₂ ≥ 2"| slP5
  slP5 -->|"x₁ ≤ 1"| slP6
  slP5 -->|"x₁ ≥ 2"| slP7
  slP6 -->|"x₂ ≤ 2"| slP8
  slP6 -->|"x₂ ≥ 3"| slP9
```

> [!warning] A slip in the slides
> The slides' tree prints $x_1 = 1.65$ at nodes 4 and 5, with $z = 4.3$ and $5.3$. The exact values are $x_1 = \tfrac53 \approx 1.67$, $z = \tfrac{13}{3} \approx 4.33$ and $z = \tfrac{16}{3} \approx 5.33$. The bounds 4 and 5 and the tree's outcome don't change. See [[gaps]].

### The algorithm in general

The course writes the method for any maximisation with integer variables. In words:

1. Solve the root's LP relaxation. Set $z^{LB} = -\infty$ and put the root in the list of active subproblems.
2. While the list isn't empty, take out one subproblem (best bound).
3. **Branch:** pick a variable with a fractional value and build the two children.
4. **Bound:** solve each child's LP to get its $z^{UB}$.
5. Discard a child that is infeasible or has $z^{UB} \le z^{LB}$. If a child's optimum is integer and beats $z^{LB}$, make it the incumbent, then discard every listed subproblem with $z^{UB} \le z^{LB}$. Otherwise add the child to the list.
6. When the list is empty, the incumbent is optimal. *(Claude: if $z^{LB}$ is still $-\infty$, the problem has no integer solution.)*

**What just happened.** Of the nine nodes, only four were branched, and one fractional node (P4) was never opened, because a single integer point made it pointless. The common slip is to choose by depth ("the newest node") instead of by best bound.

> [!question]- Check yourself: why could the tree skip P4, even though its LP optimum $(\tfrac53, 1)$ isn't integer?
> Its bound says no integer point inside it beats $z = 4$ (the LP gives 4.33, and integer values of $2x_1 + x_2$ are whole, so at most 4). The incumbent already reaches 4, so P4 can't improve on it. *(It does hold $(1, 1)$, worth 3.)*

**How the MAP asks this:** the 2012–2020 papers ask for this whole drawn tree, best bound, for 2.5–8 points; the Practice section lists them. The MAPs ask about one node of it (section 7).

*Sources: [W78 p20–23, p28–29]*

## 6. Re-optimising a subproblem with the dual simplex

On paper you solve each subproblem by drawing. A solver can't draw, and it doesn't solve each child from scratch either. A child is its parent plus one constraint, which is exactly [[l06-dual-simplex-and-reoptimisation#5. Re-optimising in branch-and-bound|Chapter 6, section 5]]: add the bound as a new row of the parent's optimal tableau, and repair it with the dual simplex method.

For P2, the bound $x_1 \le 2$ gets a slack, $x_1 + x_5 = 2$. In P1's optimal tableau, the $x_1$ row reads $x_1 + \tfrac16 x_3 + \tfrac16 x_4 = \tfrac52$. Subtracting it expresses the new row in the nonbasic variables:

$$-\tfrac16 x_3 - \tfrac16 x_4 + x_5 = -\tfrac12.$$

So $x_5 = -\tfrac12$: the bottom row still looks optimal, but the solution is infeasible. That's the dual simplex's starting point. $x_5$ leaves, the ratio test picks $x_3$ (ratio $\tfrac75$ against $\tfrac{13}{5}$ for $x_4$), and one pivot gives $x = (2, \tfrac95)$ with $z = \tfrac{29}{5}$: P2's optimum, as drawn.

For P3, the row for $x_1 \ge 3$ becomes $\tfrac16 x_3 + \tfrac16 x_4 + x_5 = -\tfrac12$. Its value is negative but it has no negative entry, so the dual simplex declares the LP infeasible, just like the picture. Chapter 6 shows both tableaus in full.

> [!note] Two slips on these slides
> The slide calls the tableau with the new row "dual infeasible" where it means dual *feasible*, and one bottom-row entry of the dual-simplex step is printed $\tfrac73$ where $\tfrac75$ is meant. Both are listed in [[gaps]]; Chapter 6 works the step correctly.

**What just happened.** Branching never needs a fresh solve: one row, then a pivot or two. A negative right-hand side with no negative entry in its row means the subproblem is infeasible.

> [!question]- Check yourself: a branching row ends up as $0.2x_3 + 0.5x_4 + x_5 = -0.4$ in a maximisation. What can you conclude?
> $x_5$ must leave (its value is negative), but no entry in its row is negative, so no variable can enter. The subproblem is infeasible: prune it.

**How the MAP asks this:** no MAP asks for this tableau. Some MAPs ask, in one multiple-choice line, when the dual simplex is used; that's Chapter 6's material.

*Sources: [W78 p24–27]*

## 7. The MAP question: what happens to this subproblem?

Since the 2022 re-do, every MAP tree question has the same shape. You get a two-variable integer program with its lines drawn, and a tree state: some nodes already solved, with their boxes. Then two 2-point questions: "if we solve the subproblem from branching on [constraint] from P$k$ next, which statements are correct?" The options are the same four every time, worded slightly differently:

| Option | When it's right |
|---|---|
| (a) the subproblem is infeasible ("impossible") | the parent's region plus the new bound is empty |
| (b) it has an integer optimal solution | its LP optimum is an integer point |
| (c) it has a fractional optimal solution | its LP optimum has a fractional coordinate |
| (d) we wouldn't need to solve it / it makes no sense to branch this way | the parent is pruned by bound, or the bound isn't the floor or ceiling of the parent's value |

### A recipe

1. **Collect the path's constraints.** List every constraint from the root to the new node: the original constraints, each ancestor's branching bound, and the new bound. Forgetting an ancestor's bound is the classic error.
2. **Check (d) first.** Is the branching bound the floor or ceiling of the parent's fractional value? Is the parent's $z^{UB}$ (rounded, if allowed) no better than the incumbent? Then the subproblem is never solved.
3. **Check (a).** Combine the bounds with the constraints. If they contradict, it's infeasible.
4. **Else solve it.** List the corners of the new region (or slide the objective line), take the best, and look at its coordinates: integer means (b), fractional means (c).

### Worked example: the November 2025 MAP 1 re-do, question 7

Maximise $3x_1 + 2x_2$ subject to $3x_1 + 2x_2 \le 7$ and $4x_1 + 4x_2 \le 11$, with $x_1, x_2$ non-negative integers. The tree state, as printed:

```mermaid
flowchart TD
  m5P1["P1<br/>(7/3, 0), z = 7<br/>zLB = −∞, zUB = 7"]
  m5P2["P2<br/>impossible"]
  m5P3["P3<br/>(2, 1/2), z = 7<br/>zUB = 7"]
  m5Q0["not yet solved"]
  m5P4["P4<br/>(5/3, 1), z = 7<br/>zUB = 7"]
  m5A["question (a)"]
  m5B["question (b)"]
  m5P1 -->|"x₁ ≤ 2"| m5P3
  m5P1 -->|"x₁ ≥ 3"| m5P2
  m5P3 -->|"x₂ ≤ 0"| m5Q0
  m5P3 -->|"x₂ ≥ 1"| m5P4
  m5P4 -->|"x₁ ≤ 1"| m5A
  m5P4 -->|"x₁ ≥ 2"| m5B
```

Every node so far has $z = 7$. That's because the objective is parallel to the first constraint, so a whole edge of each region is optimal, and the paper always reports one end of it ([[l02-lp-models-and-graphical-method#8. When there's no single best point|Chapter 2, section 8]]).

> [!question] Exam-style question (2025 MAP 1 re-do, question 7, 2 + 2 points)
> (a) We solve the subproblem from branching on $x_1 \le 1$ from P4 next. Which statements are correct? (b) Same question for $x_1 \ge 2$ from P4. Options for both: (a) impossible; (b) integer optimal solution; (c) fractional optimal solution; (d) no need to solve it.
>
> *Source: [EXAMS p293–294]*

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p289, p293–294]*
>
> **(a): C. (b): A.** Both letters are handwritten in the answer table on the paper's cover.
>
> *Why (Claude), part (a).* The path to the new node adds $x_1 \le 2$, $x_2 \ge 1$ and $x_1 \le 1$; the first is now redundant. Step 2: the bound is the floor of P4's $x_1 = \tfrac53$, and no integer point is known yet ($z^{LB} = -\infty$), so nothing is pruned: not (d). The region is non-empty, with corners $(0, 1)$, $(1, 1)$, $(1, \tfrac74)$ and $(0, \tfrac{11}{4})$. On $x_1 = 1$ the second constraint gives $x_2 \le \tfrac74$, and the first gives $x_2 \le 2$, so $\tfrac74$ is the limit. The objective at the corners is 2, 5, $\tfrac{13}{2}$ and $\tfrac{11}{2}$. The optimum $(1, \tfrac74)$ is fractional: (c).
>
> *Part (b).* Now the path has $x_1 \le 2$ (from P3) *and* $x_1 \ge 2$, so $x_1 = 2$. With $x_1 = 2$, the first constraint gives $2x_2 \le 1$, so $x_2 \le \tfrac12$, but the path also requires $x_2 \ge 1$. Contradiction: impossible, (a).

![[l10-map-2025-redo.svg]]
*The 2025 MAP 1 re-do, question 7. P4's region (orange) is $x_1 \le 2$, $x_2 \ge 1$ inside the relaxation (grey). The child $x_1 \le 1$ (dark orange) has the fractional optimum $(1, \tfrac74)$; the child $x_1 \ge 2$ would sit right of P4's region, where there is nothing.*

*(Claude: finishing the tree gives the integer optimum $(2, 0)$ with $z = 6$, found at the unsolved child $x_2 \le 0$ of P3.)*

### Worked example: a minimisation, the October 2025 MAP 1, question 7

Minimise $3x_1 + 2x_2$ subject to $3x_1 + x_2 \le 5$ and $4x_1 + 4x_2 \ge 9$, integers. For a minimisation the roles swap: each node's LP value is a *lower* bound $z^{LB}_i$ (rounded up, since the coefficients are whole), and the incumbent is an *upper* bound $z^{UB}$. The tree state, as printed:

```mermaid
flowchart TD
  m1P1["P1<br/>(0, 9/4), z = 9/2<br/>zLB = 5, zUB = +∞"]
  m1P2["P2<br/>(0, 3), z = 6<br/>integer: zUB = 6"]
  m1P3["P3<br/>(1/4, 2), z = 19/4<br/>zLB = 5, zUB = 6"]
  m1A["question (a)"]
  m1P4["P4<br/>(1, 5/4), z = 22/4<br/>zLB = 6, zUB = 6"]
  m1B["question (b)"]
  m1Q["x₂ ≥ 2: not asked"]
  m1P1 -->|"x₂ ≤ 2"| m1P3
  m1P1 -->|"x₂ ≥ 3"| m1P2
  m1P3 -->|"x₁ ≤ 0"| m1A
  m1P3 -->|"x₁ ≥ 1"| m1P4
  m1P4 -->|"x₂ ≤ 1"| m1B
  m1P4 -->|"x₂ ≥ 2"| m1Q
```

> [!question] Exam-style question (2025 MAP 1, question 7, 2 + 2 points)
> (a) We solve the subproblem from branching on $x_1 \le 0$ from P3 next. (b) We solve the subproblem from branching on $x_2 \le 1$ from P4 next. Same four options as above.
>
> *Source: [EXAMS p281–282]*

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p277, p281–282]*
>
> **(a): A. (b): D.** Both letters are in the answer table on the cover.
>
> *Why (Claude), part (a).* The path adds $x_2 \le 2$ and $x_1 \le 0$, so $x_1 = 0$. Then $4x_2 \ge 9$ needs $x_2 \ge \tfrac94$, which contradicts $x_2 \le 2$. Impossible.
>
> *Part (b).* Step 2 settles it. P4's LP value is $\tfrac{22}{4} = 5.5$, and every integer point has a whole-number $z$, so nothing in P4 costs less than 6. The incumbent P2 already costs 6. So P4 is pruned by bound, and its children are never solved: (d). This is where rounding matters: unrounded, 5.5 < 6 would keep P4 alive. Had you solved the child anyway, you'd find the fractional $(\tfrac54, 1)$ with $z = \tfrac{23}{4}$, but the key gives only (d), so ticking (c) as well would risk the wrong-answer penalty.

**What just happened.** Four checks in a fixed order: path, need, emptiness, then the LP. The two traps are forgetting an ancestor's bound and solving a child whose parent is already pruned.

> [!question]- Check yourself: the 2024 MAP 1 question
> Maximise $3x_1 + 2x_2$ subject to $2x_1 + x_2 \le 6$, $2x_1 + 3x_2 \le 9$, integers. P1's optimum is $(\tfrac94, \tfrac32)$, $z = \tfrac{39}{4}$. What happens to the subproblems $x_1 \le 2$ and $x_1 \ge 3$?
>
> *Answer:* $x_1 \le 2$: on $x_1 = 2$, the constraints allow $x_2 \le 2$ and $x_2 \le \tfrac53$, so the optimum is $(2, \tfrac53)$ with $z = \tfrac{28}{3}$: fractional, (c). $x_1 \ge 3$: the first constraint forces $x_1 = 3$, $x_2 = 0$, so $(3, 0)$ with $z = 9$: integer, (b). Those are the ticked boxes [EXAMS p260].

**How the MAP asks this:** exactly as above, in seven of the eight MAP 1s since 2022, for 2–2.5 points per part. Practice lists them all.

*Sources: [EXAMS p260, p277, p281–282, p289, p293–294]*

## 8. Branch-and-bound for a knapsack

Branch-and-bound works for any integer program, not just drawable ones. The exercise sheet runs it on the knapsacks of [[l09-knapsack-and-dynamic-programming|Chapter 9]], where every variable is binary.

Two things change. First, branching on a fractional $x_j$ gives the children $x_j = 0$ and $x_j = 1$ (the floor and ceiling of anything between 0 and 1).

Second, you don't need the simplex method for the relaxation. The sheet's tip: sort the items by value-to-weight ratio, then fill the bag in that order, taking as much of each item as fits, after first putting in any item fixed at 1 and leaving out any fixed at 0. Only the last item can end up fractional. *(Claude: this greedy fill is optimal for the relaxed knapsack, because each unit of capacity goes to the best value per unit still available.)*

### Worked example: exercise 2 on instance 1(a)

Maximise $8x_1 + 10x_2 + 2x_3 + 5x_4 + 7x_5$ subject to $2x_1 + 4x_2 + x_3 + 3x_4 + 5x_5 \le 5$, binary. The ratios are 4, 2.5, 2, $\tfrac53$ and 1.4, already in order.

1. **P1.** Item 1 fits (2 used). Item 2 needs 4 but only 3 are left, so take $\tfrac34$ of it. $x = (1, \tfrac34, 0, 0, 0)$, $z = 8 + 7.5 = 15.5$. Branch on $x_2$.
2. **P2 ($x_2 = 0$):** items 1 and 3 fit (3 used), then $\tfrac23$ of item 4. $z = 8 + 2 + \tfrac{10}{3} = \tfrac{40}{3} \approx 13.33$. **P3 ($x_2 = 1$):** item 2 first (4 used), then $\tfrac12$ of item 1. $z = 10 + 4 = 14$.
3. **Best bound: P3.** Branch on $x_1$. **P4 ($x_1 = 0$):** items 2 and 3 fill the bag exactly, $z = 12$, integer: incumbent $z^{LB} = 12$. **P5 ($x_1 = 1$):** items 1 and 2 weigh 6: infeasible.
4. **P2 is still active ($13.33 > 12$).** Branch on $x_4$. **P6 ($x_4 = 0$):** items 1 and 3, then $\tfrac25$ of item 5, $z = 12.8$. **P7 ($x_4 = 1$):** item 4, then item 1 fills the bag, $z = 13$, integer: new incumbent $z^{LB} = 13$.
5. **P6 is pruned by bound ($12.8 \le 13$).** Nothing is left: take items 1 and 4, value 13. That's the dynamic-programming answer of Chapter 9.

```mermaid
flowchart TD
  kpP1["P1<br/>(1, 3/4, 0, 0, 0), z = 15.5"]
  kpP2["P2<br/>(1, 0, 1, 2/3, 0), z = 40/3"]
  kpP3["P3<br/>(1/2, 1, 0, 0, 0), z = 14"]
  kpP4["P4<br/>(0, 1, 1, 0, 0), z = 12<br/>integer: incumbent"]
  kpP5["P5<br/>weight 6 > 5<br/>pruned: infeasible"]
  kpP6["P6<br/>(1, 0, 1, 0, 2/5), z = 12.8<br/>pruned: bound (≤ 13)"]
  kpP7["P7<br/>(1, 0, 0, 1, 0), z = 13<br/>integer: optimal"]
  kpP1 -->|"x₂ = 0"| kpP2
  kpP1 -->|"x₂ = 1"| kpP3
  kpP3 -->|"x₁ = 0"| kpP4
  kpP3 -->|"x₁ = 1"| kpP5
  kpP2 -->|"x₄ = 0"| kpP6
  kpP2 -->|"x₄ = 1"| kpP7
```

**What just happened.** The same three pruning rules, with a cheaper relaxation. Seven nodes instead of the 32 choices of full enumeration.

> [!question]- Check yourself: instance 1(b)
> Maximise $17x_1 + 10x_2 + 25x_3 + 17x_4$ subject to $5x_1 + 3x_2 + 8x_3 + 7x_4 \le 12$, binary. Find P1 and its two children.
>
> *Answer (Claude, verified by script):* the ratios 3.4, 3.33, 3.125 and 2.43 are already in order. P1 takes items 1 and 2 (8 used) and half of item 3: $z = 27 + 12.5 = 39.5$. Branch on $x_3$: $x_3 = 0$ gives $(1, 1, 0, \tfrac47)$ with $z = \tfrac{257}{7} \approx 36.71$; $x_3 = 1$ gives $(\tfrac45, 0, 1, 0)$ with $z = 38.6$. The full tree (9 nodes) ends at items 2 and 3, value 35, as in Chapter 9.

**How the MAP asks this:** it doesn't; the MAPs solve knapsacks by dynamic programming (Chapter 9). It's exercise 2 on the sheet.

*Sources: [EXR p2]*

## Putting it together

This is the 2013 first partial's question 2.1 (4 points), whose LP relaxation [[l02-lp-models-and-graphical-method#Putting it together|Chapter 2]] solved. Solve it graphically by branch-and-bound, best bound, branching first on $x_1$, and say whether there's an alternative optimal solution:

$$
\max\ 5x_1 + 5x_2 \quad \text{subject to} \quad -2x_1 + 4x_2 \le 14,\quad 2x_1 + 6x_2 \le 30,\quad 7x_1 - 3x_2 \le 23,\quad x_1, x_2 \ge 0 \text{ integer.}
$$

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p34–35]*
>
> **Root.** From Chapter 2: $(\tfrac{19}{4}, \tfrac{41}{12}) \approx (4.75, 3.42)$ with $z = \tfrac{245}{6} \approx 40.83$, so $z^{UB} = 40.83$ and $z^{LB} = -\infty$. Branch on $x_1 = 4.75$.
>
> **Node 2 ($x_1 \ge 5$):** the third constraint then needs $3x_2 \ge 35 - 23 = 12$, so $x_2 \ge 4$, while the second allows $6x_2 \le 30 - 10$, so $x_2 \le \tfrac{10}{3}$. Infeasible.
>
> **Node 3 ($x_1 \le 4$):** the objective favours both variables equally, and on $x_1 = 4$ the second constraint gives $6x_2 \le 22$, so the optimum is $(4, \tfrac{11}{3})$ with $z = 20 + \tfrac{55}{3} = \tfrac{115}{3} \approx 38.33$. The other corners of node 3 give at most 31. Branch on $x_2 = \tfrac{11}{3}$.
>
> **Node 4 ($x_2 \ge 4$):** the region is the small triangle with corners $(1, 4)$, $(3, 4)$ and $(\tfrac95, \tfrac{22}{5})$, worth 25, 35 and 31. Optimum $(3, 4)$, $z = 35$, integer: incumbent $z^{LB} = 35$.
>
> **Node 5 ($x_2 \le 3$):** the line $x_2 = 3$ meets $x_1 = 4$ at $(4, 3)$, inside the third constraint ($28 - 9 = 19 \le 23$). Optimum $(4, 3)$, $z = 35$, integer.
>
> Nothing is left. **Answer:** the optimum is $z = 35$, and yes, there is an alternative optimum: $(3, 4)$ and $(4, 3)$ both reach it. The official tree shows exactly these five nodes.

![[l10-exam-2013.svg]]
*The 2013 question. Cutting at $x_1 = 4$, then splitting at $x_2 = 3$ (orange) and $x_2 = 4$ (purple), leaves two integer optima on the dashed line $5x_1 + 5x_2 = 35$.*

> [!tip] Claude's take: hunting for alternative optima
> Older papers often ask "can you find an alternative optimal solution?". The pruning rule $z^{UB} \le z^{LB}$ throws away nodes that could only *tie* with the incumbent, so it can hide alternatives. To find them all, prune by bound only when $z^{UB} < z^{LB}$. The official 2017 answer says exactly this: a node could stop since its bound can't *beat* 34, but it carries on to check for alternative optima, and finds none [EXAMS p140].

*Sources: [EXAMS p34–35, p140]*

## Key takeaways

- The LP relaxation drops the integer requirement. For a max its value is an upper bound on the integer optimum (rounded down if the objective coefficients are whole); for a min, a lower bound (rounded up).
- Rounding the LP optimum can give infeasible or poor points, and listing every integer point is too slow. Branch-and-bound enumerates implicitly.
- Branch on a fractional value $v$: one child adds $x_j \le \lfloor v \rfloor$, the other $x_j \ge \lceil v \rceil$. Every child keeps all its ancestors' constraints.
- Prune a subproblem if its LP is infeasible, if its optimum is integer (update the incumbent if better), or if its bound can't beat the incumbent ($z^{UB} \le z^{LB}$).
- Choose the next subproblem by best bound. Stop when no active subproblem is left: the incumbent is optimal.
- For the MAP's tree-state questions: collect the path's constraints, check whether the node is needed at all, then whether it's empty, then solve it.

## Words to know

| Term | Meaning |
|---|---|
| branch-and-bound | Exact method for integer programs: solve LP relaxations, split on fractional variables, prune what can't win |
| LP relaxation | The integer program with the integer requirements dropped; an ordinary LP |
| upper bound | A value the optimum can't exceed; for a max, a subproblem's LP value |
| explicit enumeration | Listing every integer solution and comparing them all |
| implicit enumeration | Considering every solution, but ruling most out in groups without listing them; branch-and-bound is one |
| branching | Splitting a subproblem into two by adding $x_j \le \lfloor v \rfloor$ to one and $x_j \ge \lceil v \rceil$ to the other |
| subproblem | The original problem plus the bounds added by branching; a node of the tree |
| branch-and-bound tree | The tree of subproblems, with the root (original problem) on top and each branching bound on an edge |
| incumbent | The best integer solution found so far |
| lower bound | A value the optimum is at least as good as; for a max, the incumbent's value $z^{LB}$ |
| pruning | Removing a subproblem from the tree without branching it further |
| pruning by infeasibility | Pruning a subproblem whose LP has no solution |
| pruning by integrality | Pruning a subproblem whose LP optimum is already integer (after updating the incumbent) |
| pruning by bound | Pruning a subproblem whose bound can't beat the incumbent: $z^{UB} \le z^{LB}$ for a max |
| active subproblem | A solved subproblem that wasn't pruned and waits to be branched |
| best-bound rule | Branch next the active subproblem with the best bound (highest $z^{UB}$ for a max) |

## What to skip

- **The model-building and model-solving checklist.** It opens the deck and describes the process of Chapter 1, not a method.
- **The list of other solution approaches.** Of "polyhedral analysis" and "other", the polyhedral one is next: Chapter 11 covers cutting planes (Gomory cuts) that shrink the relaxation, branch-and-cut (cuts added inside this chapter's tree) and preprocessing.
- **The set notation of the general algorithm.** Know the six steps in section 5, not the symbols such as $X(P)$ and $L \leftarrow L \cup \{P_\ell\}$.
- **Full dual-simplex tableaus for each node:** no MAP asks for them, and Chapter 6 has them if a written paper does.
- **The bibliography slides.**

## Practice

- **Warm-up:** the check questions in sections 1–8.
- **Exercise sheet, exercise 2:** knapsack branch-and-bound. Instance 1(a) is section 8, and 1(b) is its check question. Then exercise 3 below.

> [!question] Exercise 3 and instance 1(c)
> 3(a) Maximise $3x_1 + 2x_2$ subject to $2x_1 + 5x_2 \le 25$, $5x_1 + 2x_2 \le 25$, $x_1 + x_2 \le 7$, integers. 3(b) Minimise $-3x_1 + x_2$ subject to $16x_1 - 4x_2 \le 13$, $-3x_1 - 2x_2 \le -8$, integers. These are R1(a) and R1(b), whose LP relaxations [[l02-lp-models-and-graphical-method#Practice|Chapter 2's practice]] solves. 1(c) Maximise $7x_1 + 5.5x_2 + 3.5x_3 + 5.5x_4$ subject to $4.5x_1 + 3x_2 + 2x_3 + 3x_4 \le 7$, binary.

> [!note]- Claude-written solutions (verified 2026-12-05 by script: exact LPs at every node and brute-force enumeration)
> **3(a).** Branch on $x_1$ first. Root $(\tfrac{11}{3}, \tfrac{10}{3})$, $z = \tfrac{53}{3}$. $x_1 \le 3$: $(3, \tfrac{19}{5})$, $z = 16.6$. $x_1 \ge 4$: $(4, \tfrac52)$, $z = 17$, branched first. Its children: $x_2 \le 2$ gives $(\tfrac{21}{5}, 2)$, $z = 16.6$; $x_2 \ge 3$ is infeasible ($5 \times 4 + 2 \times 3 = 26 > 25$). Two nodes now tie at 16.6. Either order works: from $(\tfrac{21}{5}, 2)$, $x_1 \le 4$ gives $(4, 2)$, $z = 16$, integer, and $x_1 \ge 5$ gives $(5, 0)$, $z = 15$. From $(3, \tfrac{19}{5})$, $x_2 \le 3$ gives $(3, 3)$, $z = 15$, and $x_2 \ge 4$ gives $(\tfrac52, 4)$, $z = 15.5 < 16$, pruned by bound. **Answer:** $(4, 2)$ with $z = 16$, unique.
>
> **3(b).** It's a minimisation, so the best bound is the *lowest* LP value. Root $(\tfrac{29}{22}, \tfrac{89}{44})$, $z = -\tfrac{85}{44} \approx -1.93$. $x_1 \le 1$: $(1, \tfrac52)$, $z = -0.5$. $x_1 \ge 2$: $(2, \tfrac{19}{4})$, $z = -1.25$, branched first. Its children: $x_2 \le 4$ is infeasible ($16x_1 \le 29$ forces $x_1 < 2$); $x_2 \ge 5$ gives $(\tfrac{33}{16}, 5)$, $z = -\tfrac{19}{16}$. Then $x_1 \le 2$ gives $(2, 5)$, $z = -1$, integer: incumbent. $x_1 \ge 3$ gives $(3, \tfrac{35}{4})$, $z = -0.25$, and the node $x_1 \le 1$ has $-0.5$; both are worse than $-1$, so pruned by bound. **Answer:** $(2, 5)$ with $z = -1$.
>
> **1(c).** Items 2 and 4 tie on ratio ($\tfrac{11}{6}$), which makes the tree long: 19 nodes with best bound. Root $(0, 1, \tfrac12, 1)$, $z = 12.75$. **Answer:** items 2 and 4, value 11, matching Chapter 9's dynamic programming.

### Past MAPs: what happens to this subproblem?

Every question is two-variable, drawn, with the tree state given. Sections 4 and 7 worked the 2022 MAP 1 root box and both 2025 papers (paper pages: [[map1-2022-10-17#II.3b|October 2022]], [[map1-2025-10-03#Q7a|October 2025]], [[map1-redo-2025-11-05#Q7a|November 2025 re-do]]); here are the rest. Each maximises, with $x_1, x_2$ non-negative integers.

| MAP, question, page | Objective; constraints | Root LP optimum | Subproblems asked |
|---|---|---|---|
| [[map1-redo-2022-11-14#II.3a\|2022 MAP 1 re-do]], II.3, p228 | $x_1 + 8x_2$; $2x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 3$ | $(0, \tfrac32)$, $z = 12$ | $x_2 \le 1$; $x_2 \ge 2$ |
| [[map1-redo-2023-11-06#II.3a\|2023 MAP 1 re-do]], II.3, p245 | $x_1 + 4x_2$; $2x_1 + 3x_2 \le 11$, $x_1 + x_2 \le 5$ | $(0, \tfrac{11}{3})$, $z = \tfrac{44}{3}$ | $x_2 \le 3$; $x_2 \ge 4$ |
| [[map1-2024-10-04#II.3a\|2024 MAP 1]], II.3, p260 | section 7's check question | $(\tfrac94, \tfrac32)$, $z = \tfrac{39}{4}$ | $x_1 \le 2$; $x_1 \ge 3$ |
| [[map1-redo-2024-11-06#II.3a\|2024 MAP 1 re-do]], II.3, p265 | $2x_1 + 5x_2$; $2x_1 + 3x_2 \le 6$, $x_1 - x_2 \ge -1$ | $(\tfrac35, \tfrac85)$, $z = \tfrac{46}{5}$ | $x_2 \le 0$; $x_2 \ge 2$ |

> [!success]- Official answers (ticked boxes), worked out
>
> *Source: [EXAMS p228, p245, p260, p265]*
>
> **2022 re-do: (b), then (a).** $x_2 \le 1$: the corners are $(0,0)$, $(2,0)$, $(\tfrac53, \tfrac23)$, $(1,1)$, $(0,1)$, worth 0, 2, 7, 9, 8, so $(1, 1)$, $z = 9$, integer. $x_2 \ge 2$: $x_1 + 4 \le 3$ is impossible.
>
> **2023 re-do: (b), then (a).** $x_2 \le 3$: on $x_2 = 3$, $2x_1 \le 2$, so $(1, 3)$, $z = 13$, integer (the corner $(4, 1)$ gives only 8). $x_2 \ge 4$: $3 \times 4 = 12 > 11$. Infeasible.
>
> **2024: (c), then (b).** See section 7's check question.
>
> **2024 re-do: (d), then (a).** $x_2 = \tfrac85$, so the left branch should be $x_2 \le 1$; with $x_2 \le 0$ the points with $x_2 = 1$ are lost (section 3's check question). $x_2 \ge 2$: then $2x_1 \le 0$, so $x_1 = 0$, and $x_1 - x_2 = -2 < -1$. Infeasible.
>
> *(Claude, by script.)* The integer optima are $(1, 1)$ with 9, $(1, 3)$ with 13, $(3, 0)$ with 9, and $(1, 1)$ with 7.

### Older papers: the whole tree, drawn

From 2012 to 2020, every first partial and first re-do in the compilation, and the 2013 final, had one graphical branch-and-bound question (2.5–8 points), usually best bound and sometimes "branch first on $x_j$". Solve the relaxation (Chapter 2's practice has several), then build the tree. Each maximises, with $x \ge 0$ integer.

| Paper, question, pages | Objective; constraints | Branch first on | Root LP | Integer optimum |
|---|---|---|---|---|
| 2012 1st partial, 2.1, p3–4 | $5x_1 + 4x_2$; $3x_1 + 4x_2 \le 11$ | (only $x_1$ fractional) | $(\tfrac{11}{3}, 0)$, $\tfrac{55}{3}$ | $(3, 0)$, 15 |
| 2013 final, A2.1, p19–20 | $x_1 + 1.5x_2$; $2x_1 + x_2 \le 10$, $1.5x_1 + 3x_2 \le 20$ | $x_2$ | $(\tfrac{20}{9}, \tfrac{50}{9})$, $\tfrac{95}{9}$ | $(1, 6)$, 10 |
| 2013 1st partial, 2.1, p34–35 | see [[l10-branch-and-bound#Putting it together]] | $x_1$ | $(\tfrac{19}{4}, \tfrac{41}{12})$, $\tfrac{245}{6}$ | $(3, 4)$ and $(4, 3)$, 35 |
| Jan 2014 re-do, 2.1, p49–50 | $5x_1 + 8x_2$; $x_1 + x_2 \le 6$, $5x_1 + 9x_2 \le 45$ | $x_2$ | $(\tfrac94, \tfrac{15}{4})$, $\tfrac{165}{4}$ | $(0, 5)$, 40 |
| 2014 1st partial, 2.1, p61–62 | $6x_1 + 5x_2$; $3x_1 + 2x_2 \le 12$, $9x_1 + 11x_2 \le 45$ | $x_1$ | $(\tfrac{14}{5}, \tfrac95)$, $\tfrac{129}{5}$ | $(4, 0)$, 24 |
| 2015 1st re-do, 2.1, p75 | $12x_1 + 10x_2$; $9x_1 + 6x_2 \le 36$, $9x_1 + 11x_2 \le 45$ | $x_1$ | $(\tfrac{14}{5}, \tfrac95)$, $\tfrac{258}{5}$ | $(4, 0)$, 48 (Claude; no official answer) |
| 2015 1st partial, 2.1, p91–92 | as 2014 (first constraint halved) | $x_1$ | as 2014 | $(4, 0)$, 24 |
| 2016 1st re-do, 2.1, p104–105 | $2x_1 + x_2$; $x_1 - x_2 \le 5$, $4x_1 + 3x_2 \le 10$ | $x_1$ | $(\tfrac52, 0)$, 5 | $(2, 0)$ and $(1, 2)$, 4 |
| 2016 1st partial, 2.1, p118–119 | $-x_1 + 4x_2$; $-10x_1 + 20x_2 \le 22$, $5x_1 + 10x_2 \le 49$, $x_1 \le 5$ | (only $x_1$ fractional) | $(\tfrac{19}{5}, 3)$, $\tfrac{41}{5}$ | $(2, 2)$, 6 |
| 2017 1st re-do, 2.1, p135 | $12x_1 + 16x_2$; $2x_1 + 3x_2 \le 18$, $10x_1 + 7x_2 \le 70$ | $x_2$ | $(\tfrac{21}{4}, \tfrac52)$, 103 | $(3, 4)$, 100 |
| 2017 1st partial, 2.1, p139–140 | $3x_1 + 5x_2$; $2x_1 + 4x_2 \le 25$, $x_1 \le 8$, $2x_2 \le 10$ | (only $x_2$ fractional) | $(8, \tfrac94)$, $\tfrac{141}{4}$ | $(8, 2)$, 34, unique |
| 2018 1st re-do, 2.1, p152 | $8x_1 + 4.5x_2$; $2x_1 + 2x_2 \le 14$, $12x_1 + 5x_2 \le 60$ | $x_1$ | $(\tfrac{25}{7}, \tfrac{24}{7})$, 44 | $(3, 4)$, 42 (Claude; the paper solves only the LP) |
| 2019 1st partial, 2.1, p165–166 | $7x_1 + 3x_2$; $2x_1 + 5x_2 \le 30$, $8x_1 + 3x_2 \le 48$ | $x_1$ | $(\tfrac{75}{17}, \tfrac{72}{17})$, $\tfrac{741}{17}$ | $(6, 0)$, 42 |
| 2020 1st re-do, 2.1, p177 | $6x_1 + 10x_2$ on the 2017 partial's constraints | (as 2017) | $(8, \tfrac94)$, $\tfrac{141}{2}$ | $(8, 2)$, 68 (Claude; the answer points to the 2017 tree) |

*Every row was re-solved by Claude with exact fractions and checked against brute-force enumeration; the integer optima agree with every official answer.* Two warnings about the official trees. The typed answers of 2012 and the 2013 final swap the labels $z^{LB}$ and $z^{UB}$ in the boxes [EXAMS p4], [EXAMS p20]. And a few handwritten values are rounding slips: 10.26 for $\tfrac{41}{4} = 10.25$ [EXAMS p20], and 103.5 for the 2017 re-do's root value 103 [EXAMS p135].

*Sources: [EXAMS p3–4, p19–20, p34–35, p49–50, p61–62, p75, p91–92, p104–105, p118–119, p135, p139–140, p152, p165–166, p177]*

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. The LP relaxation | W78 p6–8, p10–12, p21 |
| 2. Rounding and enumeration | W78 p9, p13–16 |
| 3. Branching | W78 p17–19 |
| 4. Bounds and pruning | W78 p17, p21–22, p28 |
| 5. Best bound, full tree, algorithm | W78 p20–23, p28–29 |
| 6. Re-optimising with the dual simplex | W78 p24–27 |
| 7. The MAP question | EXAMS p260, p277, p281–282, p289, p293–294 |
| 8. Knapsack | EXR p2 |
| Putting it together | EXAMS p34–35, p140 |
| Skipped (see What to skip) | W78 p1–5, p9 (the "polyhedral" bullet), p28–29 (set notation), p30–31; the second deck in the file, p32–63, is Chapter 11 |
