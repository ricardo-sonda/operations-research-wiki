---
title: "Chapter 6 · Re-optimising: new constraints and the dual simplex"
type: lecture
chapter: 6
sources: [LPR, W12, W78, EXAMS]
map: 1
tier: must
hours: 2.5
topics: []
tags: [lecture, linear-programming, integer-programming]
updated: 2026-12-05
---

> [!abstract] In this chapter
> What to do when a constraint is added to an LP you've already solved: fit it into the optimal tableau, then repair it with the **dual simplex method** instead of starting over. Branch-and-bound and cutting planes (Chapters 10–11) do this all the time. MAP 1 asks when the dual simplex is used; older papers ask you to run it. Time: about 2.5 hours.

## Before you start

- **Pivoting a tableau.** [[l04-simplex-tableau#2. The three rules, and a full run|Chapter 4, section 2]]. The dual simplex pivots exactly the same way; only the choice of pivot changes.
- **Minimisation tableaus.** [[l04-simplex-tableau#5. Minimisation tableaus|Chapter 4, section 5]]: for a min, the tableau is optimal when every $z_j - c_j \le 0$.
- **Useful, not required:** [[l05-duality#6. Reading the dual solution from the optimal tableau|Chapter 5, section 6]] (the dual solution sits in the bottom row). It explains the name "dual simplex".

## What you'll be able to do

- Add a new constraint to an optimal tableau: rewrite it in the nonbasic variables and append it as a new row.
- Say when the dual simplex method is used (optimal but infeasible), and when the primal simplex is used instead.
- Run the dual simplex by hand: leaving row, ratio test on the negative entries, pivot.
- Recognise from one row that a subproblem has no feasible solution.
- Re-optimise after a branching constraint or a Gomory cut, as the 2012–2020 papers ask.

## 1. A new constraint arrives

You've solved an LP, and then someone adds a constraint. Sometimes it's a manager ("we can only ship 8 units"). Far more often in this course it's an algorithm. Branch-and-bound ([[l10-branch-and-bound|Chapter 10]]) adds bounds such as $x_1 \le 2$, and cutting planes ([[l11-cutting-planes-and-preprocessing|Chapter 11]]) add cuts. Each time you need the new optimum.

Solving the whole LP again from the origin would throw away all the work done so far. The new optimum is usually close to the old one, so it's faster to start from the old optimal tableau. Starting from the old optimum after a change is called **re-optimising**.

### The running example

Take the small LP from Chapters 3 and 4: maximise $z = x_1 + 2x_2$ subject to $x_1 + x_2 \le 6$ and $x_2 \le 3$, with slacks $x_3$ and $x_4$. Chapter 4's check question solved it. The optimum is $x_1 = 3$, $x_2 = 3$, with $z = 9$:

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| | $c_j$ | 1 | 2 | 0 | 0 | |
| 1 | $x_1$ | 1 | 0 | 1 | −1 | 3 |
| 2 | $x_2$ | 0 | 1 | 0 | 1 | 3 |
| | $z_j - c_j$ | 0 | 0 | 1 | 1 | 9 |

Now a new constraint arrives: $x_1 + 2x_2 \le 8$.

The first question is whether the old optimum still satisfies it. Here $3 + 2 \cdot 3 = 9 > 8$, so it doesn't: the new line cuts the old optimum off. If it had satisfied the new constraint, you'd be done. Adding a constraint only removes points, so a best point that survives is still the best (Claude).

![[l06-new-constraint.svg]]

The picture shows what happens. The dashed line removes a small triangle around the old corner (3, 3). The new region's best points lie on the dashed line itself, between (2, 3) and (4, 2).

### The method

1. **Check the old optimum.** Test it against the new constraint. If it satisfies it, stop: nothing changes.
2. **Add a slack.** Give the new constraint its own slack variable. Here: $x_1 + 2x_2 + x_5 = 8$.
3. **Rewrite the new equation in the nonbasic variables.** Replace each basic variable by its expression from its own tableau row (its dictionary line from [[l03-simplex-method#5. Simplex steps, in plain algebra|Chapter 3]]).
4. **Append it as a new row.** The new slack is its basic variable. Give the slack a new column, with 0 in all the old rows and 0 in the bottom row.

Step 3 matters because a tableau is only readable when each basic variable's column is a unit column: 1 in its own row, 0 everywhere else. That's what lets you read the solution off the $\hat b_i$ column. If the new row still had a 2 under $x_2$, the tableau would be broken.

### Worked example

Solve the new equation for its slack: $x_5 = 8 - x_1 - 2x_2$. The basic variables are $x_1$ and $x_2$. Their rows say:

- $x_1 + x_3 - x_4 = 3$, so $x_1 = 3 - x_3 + x_4$.
- $x_2 + x_4 = 3$, so $x_2 = 3 - x_4$.

Substitute both:

$$x_5 = 8 - (3 - x_3 + x_4) - 2(3 - x_4) = 8 - 3 + x_3 - x_4 - 6 + 2x_4 = -1 + x_3 + x_4.$$

Move everything to the left: $-x_3 - x_4 + x_5 = -1$. That's the new row. In words, the slack of the new constraint is $-1$ at the old corner: the old optimum uses 9 where only 8 is allowed.

> [!tip] Claude's take: the row-operation shortcut
> Substituting is error-prone under exam pressure. Instead, write the new constraint as a row with its slack, then subtract each basic variable's coefficient times that variable's row. Here $x_1$ has coefficient 1 and $x_2$ has 2:
>
> $$(1, 2, 0, 0, 1 \mid 8) - 1 \times (1, 0, 1, -1, 0 \mid 3) - 2 \times (0, 1, 0, 1, 0 \mid 3) = (0, 0, -1, -1, 1 \mid -1).$$
>
> Same row, and the zeros under $x_1$ and $x_2$ appear by construction.

The extended tableau:

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| | $c_j$ | 1 | 2 | 0 | 0 | 0 | |
| 1 | $x_1$ | 1 | 0 | 1 | −1 | 0 | 3 |
| 2 | $x_2$ | 0 | 1 | 0 | 1 | 0 | 3 |
| 0 | $x_5$ | 0 | 0 | −1 | −1 | 1 | −1 |
| | $z_j - c_j$ | 0 | 0 | 1 | 1 | 0 | 9 |

Look at the two halves. The bottom row didn't change, and every entry is $\ge 0$, so the tableau still passes the optimality test. But $x_5 = -1$ is negative, and variables must be non-negative. So this tableau is **optimal but infeasible**. The primal simplex method of Chapter 4 can't handle that, because its ratio test assumes every $\hat b_i \ge 0$.

**What just happened.** The new constraint became one extra row, written only in the nonbasic variables. Its $\hat b_i$ is negative exactly when the old optimum violates it, and it tells you by how much. The most common slip is forgetting step 3: a row with non-zero entries under basic variables gives nonsense later.

> [!question]- Check yourself: add $x_2 \le 2$ instead of $x_1 + 2x_2 \le 8$
> The old optimum has $x_2 = 3 > 2$, so it's cut off. With slack $x_5$: $x_5 = 2 - x_2 = 2 - (3 - x_4) = -1 + x_4$. The new row is $(0, 0, 0, -1, 1 \mid -1)$. Shortcut check: $(0, 1, 0, 0, 1 \mid 2) - 1 \times (0, 1, 0, 1, 0 \mid 3) = (0, 0, 0, -1, 1 \mid -1)$. ✓ And if the new constraint were $x_1 \le 4$? Then $3 \le 4$ holds, and the old optimum stays optimal.

**How the MAP asks this:** not on its own. It's the first half of Exercise 9 ([[l06-dual-simplex-and-reoptimisation#Putting it together]]), and of every older exam question in sections 5 and 6.

*Sources: [LPR p111–112], [W12 p74–75]*

## 2. Optimal but infeasible

A tableau can have two good properties, and the two simplex methods differ in which one they protect.

A **feasible tableau** has every $\hat b_i \ge 0$. Its basic solution then satisfies all the constraints: it's a corner of the region. The other property is Chapter 4's optimality test on the bottom row: every $z_j - c_j \ge 0$ for a max, every $z_j - c_j \le 0$ for a min. A tableau with both properties is finished.

| | Bottom row passes the optimality test | Bottom row fails it |
|---|---|---|
| Every $\hat b_i \ge 0$ | Done: this is the optimum | Primal simplex (Chapters 3–4) |
| Some $\hat b_i < 0$ | Dual simplex (this chapter) | Neither method starts here (not taught in the course) |

The **primal simplex method** is the method you know: it moves from feasible tableau to feasible tableau, improving $z$, and stops at the first one that passes the optimality test. The **dual simplex method** is its mirror image. It moves between tableaus that all pass the optimality test, and stops at the first one that's feasible.

Picture the difference on the figure in section 1. The primal simplex walks along corners *inside* the region, with $z$ getting better. The dual simplex starts at a point *outside* the region that's "too good to be true" ($z = 9$ at the cut-off corner). Each step makes $z$ a little worse until the point lands inside. The first feasible point it reaches is the optimum.

> [!tip] Claude's take: why it's called "dual"
> Chapter 5, section 6 showed that the bottom row under the slack columns holds a dual solution. Passing the optimality test means exactly that this dual solution is *feasible*. So the dual simplex keeps the dual feasible and improves the dual's objective at each step: it's the primal simplex run on the dual problem, but written in the primal's tableau. That's why $z$ (which equals the dual's objective) never rises during a maximisation: each step lowers it or, in a tie at zero, leaves it alone.

> [!warning] A slip in the slides
> The branch-and-bound slides describe the tableau after adding a constraint as "primal optimal (i.e., dual infeasible)". It should say dual *feasible*: an optimal-looking bottom row is a feasible dual solution. The rest of that sentence (primal infeasible, so dual not yet optimal) is right. See [[gaps]].

> [!question]- Check yourself: a maximisation tableau has bottom row $(0, 0, 2, 0, 1 \mid 15)$ and $\hat b$ column $(4, -1, 3)$. Which method do you use?
> The bottom row is all $\ge 0$, so it passes the optimality test for a max. One $\hat b_i$ is negative, so it's infeasible. Optimal but infeasible: the dual simplex.

**How the MAP asks this:** a two-point multiple-choice question.

> [!question] Past MAP: October 2024, MAP 1, question II.1 (2 points)
> The dual simplex algorithm performs an iteration when the current basic solution is: (a) optimal and feasible; (b) neither optimal nor feasible; (c) optimal but not feasible; (d) feasible but not optimal.

> [!success]- Official answer
>
> *Source: [EXAMS p259]*
>
> **Answer: (c).** *Why (Claude):* (a) means you're finished, so no iteration is needed. (d) is the primal simplex's situation. (b) fits neither method: the dual simplex needs the optimality test to hold before it starts.

*Sources: [LPR p112–114], [W12 p75–77], [W78 p24]*

## 3. The dual simplex method, step by step

### The rules of one iteration

The primal simplex picks the entering column first and the leaving row second. The dual simplex does it the other way round: first the leaving row, then the entering column.

1. **Leaving row.** Pick a row with $\hat b_i < 0$. Its basic variable leaves. Any negative row is allowed; the usual choice, and the one in the course's example, is the most negative.
2. **Entering column.** Look only at columns with a *negative* entry in the leaving row. For each one, divide the absolute value of its $z_j - c_j$ by the absolute value of that entry. The column with the smallest ratio enters. This is the **dual ratio test**.
3. **Infeasibility check.** If the leaving row has no negative entry at all, stop: the LP has no feasible solution.
4. **Pivot.** The pivot element is the entry where the leaving row and the entering column cross. Pivot exactly as in Chapter 4.
5. **Repeat.** Continue until every $\hat b_i \ge 0$. The bottom row still passes the optimality test, so the tableau is optimal.

| | Primal simplex | Dual simplex |
|---|---|---|
| Keeps | every $\hat b_i \ge 0$ | the optimality test on the bottom row |
| Chooses first | the entering column (best $z_j - c_j$) | the leaving row (negative $\hat b_i$) |
| Ratio test over | *positive* entries of the entering column | *negative* entries of the leaving row |
| Ratio | $\hat b_i$ / entry | $\lvert z_j - c_j \rvert$ / $\lvert$entry$\rvert$ |
| Stops when | the bottom row passes the test | every $\hat b_i \ge 0$ |

### Why the rules work

**Why a negative entry.** Pivoting divides the leaving row by the pivot element. A negative $\hat b_i$ divided by a negative pivot becomes positive, so the entering variable gets a non-negative value. A positive pivot would keep it negative.

**Why the smallest ratio.** Pivoting adds a multiple of the pivot row to the bottom row, and the size of that multiple is the entering column's ratio. Bottom-row entries above negative pivot-row entries move toward zero. The smallest ratio is the biggest step that keeps them all on the right side of zero. A bigger one would push some entry past zero and break the optimality test; section 5 shows this with numbers.

**Why no negative entry means infeasible.** Then the row reads "non-negative numbers times non-negative variables, plus the basic variable, equals a negative number". The left side can never be negative, so no solution exists (Claude). Section 5 has an example.

> [!tip] Claude's take: always use absolute values in the ratio
> The algorithm's pseudocode writes the ratio as $\bar c_j$ divided by the (negative) row entry. That's written for a minimisation, where both numbers are negative and the ratio comes out positive. For a maximisation the signed ratios are negative, and the official exam answers pick the one closest to zero, such as $-\tfrac{2}{23}$ over $-\tfrac{10}{7}$ [EXAMS p36]. Taking absolute values gives one rule for both cases: smallest ratio wins.

### Worked example: finishing section 1

Back to the tableau with the new row. The marks are as in Chapter 4: ← leaving row, ↓ entering column, bold in brackets for the pivot element.

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ ↓ | $x_5$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| 1 | $x_1$ | 1 | 0 | 1 | −1 | 0 | 3 |
| 2 | $x_2$ | 0 | 1 | 0 | 1 | 0 | 3 |
| 0 | $x_5$ ← | 0 | 0 | −1 | **(−1)** | 1 | −1 |
| | $z_j - c_j$ | 0 | 0 | 1 | 1 | 0 | 9 |
| | ratio | — | — | 1/1 = 1 | 1/1 = 1 | — | |

- **Leaving row:** only $x_5$ is negative, so $x_5$ leaves.
- **Entering column:** the negative entries of the $x_5$ row are under $x_3$ and $x_4$. Both ratios are $1/1 = 1$, a tie. The course's solution picks $x_4$; either is allowed.
- **Pivot.** The pivot element is the $-1$ under $x_4$:
  - New $x_4$ row: the $x_5$ row divided by $-1$: $(0, 0, 1, 1, -1 \mid 1)$.
  - $x_1$ row: its $x_4$ entry is $-1$, so add 1 times the new row: $(1, 0, 1, -1, 0 \mid 3) + (0, 0, 1, 1, -1 \mid 1) = (1, 0, 2, 0, -1 \mid 4)$.
  - $x_2$ row: its entry is 1, so subtract: $(0, 1, 0, 1, 0 \mid 3) - (0, 0, 1, 1, -1 \mid 1) = (0, 1, -1, 0, 1 \mid 2)$.
  - Bottom row: its entry is 1, so subtract: $(0, 0, 1, 1, 0 \mid 9) - (0, 0, 1, 1, -1 \mid 1) = (0, 0, 0, 0, 1 \mid 8)$.

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| 1 | $x_1$ | 1 | 0 | 2 | 0 | −1 | 4 |
| 2 | $x_2$ | 0 | 1 | −1 | 0 | 1 | 2 |
| 0 | $x_4$ | 0 | 0 | 1 | 1 | −1 | 1 |
| | $z_j - c_j$ | 0 | 0 | 0 | 0 | 1 | 8 |

Every $\hat b_i \ge 0$ now, and the bottom row is still $\ge 0$, so this is optimal: $x_1 = 4$, $x_2 = 2$, $z = 8$. Check: $\sum c_B \hat b_i = 1 \cdot 4 + 2 \cdot 2 + 0 \cdot 1 = 8$. ✓ The value $x_4 = 1$ says the old constraint $x_2 \le 3$ has one unit to spare, and indeed $x_2 = 2$.

Notice the 0 under the nonbasic $x_3$. As in Chapter 4, section 4, that signals multiple optima. Had you broken the tie the other way ($x_3$ entering), you'd have landed on (2, 3), also with $z = 8$ (Claude). The figure shows why: the new constraint $x_1 + 2x_2 = 8$ is parallel to the objective, so the whole edge between (2, 3) and (4, 2) is optimal.

**What just happened.** One pivot repaired the negative value while keeping the bottom row $\ge 0$. And $z$ fell from 9 to 8: the price of the new constraint. In the dual simplex, $z$ never improves from step to step, which is normal. The common mistake is to run the *primal* ratio test here, on positive entries of a column.

> [!question]- Check yourself: finish the $x_2 \le 2$ example from section 1
> The new row is $(0, 0, 0, -1, 1 \mid -1)$. $x_5$ leaves. Only $x_4$ has a negative entry, with ratio $1/1 = 1$, so $x_4$ enters. After the pivot: $x_1$ row $(1, 0, 1, 0, -1 \mid 4)$, $x_2$ row $(0, 1, 0, 0, 1 \mid 2)$, $x_4$ row $(0, 0, 0, 1, -1 \mid 1)$, bottom row $(0, 0, 1, 0, 1 \mid 8)$. So $x = (4, 2)$ with $z = 8$, and this time the optimum is unique (the nonbasic $x_3$ and $x_5$ both have positive bottom-row entries).

**How the MAP asks this:** the 2022 MAP 1 multiple choice pairs each simplex method with its situation (see [[l06-dual-simplex-and-reoptimisation#Practice]]). The 2012–2020 papers ask for the full pivot, as in section 6.

*Sources: [LPR p112, p114], [W12 p75, p77], [EXAMS p36]*

## 4. Starting from scratch with ≥ constraints

Chapter 4 said that $\ge$ constraints stop the simplex method from starting at the origin. The dual simplex removes that obstacle in one common case: a minimisation whose costs are all non-negative.

### Worked example

Minimise $z = 6x_1 + 3x_2$ subject to $x_1 \ge 1$ and $x_1 + x_2 \ge 2$, with $x_1, x_2 \ge 0$. (Chapter 5 found this LP's dual solution in a check question.)

**Set up.** Multiply each $\ge$ row by $-1$ to make it a $\le$ row: $-x_1 \le -1$ and $-x_1 - x_2 \le -2$. Add slacks: $-x_1 + x_3 = -1$ and $-x_1 - x_2 + x_4 = -2$. With the slacks basic, they take the values $-1$ and $-2$: the origin violates both constraints. The bottom row is $-c_j$, so $(-6, -3, 0, 0)$. All entries are $\le 0$, which passes the *minimisation* test. Optimal but infeasible: dual simplex.

**Iteration 0.** Both rows are negative. Take the most negative, $x_4$ ($-2$). Its negative entries are under $x_1$ and $x_2$, with ratios $\lvert -6 \rvert / 1 = 6$ and $\lvert -3 \rvert / 1 = 3$. The smallest is 3, so $x_2$ enters.

| $c_B$ | Basis | $x_1$ | $x_2$ ↓ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| | $c_j$ | 6 | 3 | 0 | 0 | |
| 0 | $x_3$ | −1 | 0 | 1 | 0 | −1 |
| 0 | $x_4$ ← | −1 | **(−1)** | 0 | 1 | −2 |
| | $z_j - c_j$ | −6 | −3 | 0 | 0 | 0 |
| | ratio | 6 | 3 | — | — | |

**Iteration 1.** New $x_2$ row: the $x_4$ row divided by $-1$, $(1, 1, 0, -1 \mid 2)$. The $x_3$ row has 0 under $x_2$, so it stays. Bottom row: its entry is $-3$, so add 3 times the new row: $(-6, -3, 0, 0 \mid 0) + 3 \times (1, 1, 0, -1 \mid 2) = (-3, 0, 0, -3 \mid 6)$. Now $x_3 = -1$ is still negative, so $x_3$ leaves. Its only negative entry is under $x_1$, ratio $3/1 = 3$, so $x_1$ enters.

| $c_B$ | Basis | $x_1$ ↓ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| 0 | $x_3$ ← | **(−1)** | 0 | 1 | 0 | −1 |
| 3 | $x_2$ | 1 | 1 | 0 | −1 | 2 |
| | $z_j - c_j$ | −3 | 0 | 0 | −3 | 6 |

**Iteration 2.** New $x_1$ row: $(1, 0, -1, 0 \mid 1)$. $x_2$ row: subtract it, $(1, 1, 0, -1 \mid 2) - (1, 0, -1, 0 \mid 1) = (0, 1, 1, -1 \mid 1)$. Bottom row: add 3 times it, $(-3, 0, 0, -3 \mid 6) + 3 \times (1, 0, -1, 0 \mid 1) = (0, 0, -3, -3 \mid 9)$.

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| 6 | $x_1$ | 1 | 0 | −1 | 0 | 1 |
| 3 | $x_2$ | 0 | 1 | 1 | −1 | 1 |
| | $z_j - c_j$ | 0 | 0 | −3 | −3 | 9 |

All $\hat b_i \ge 0$: optimal, with $x = (1, 1)$ and $z = 9$. Check: $6 \cdot 1 + 3 \cdot 1 = 9$. ✓ The $-3, -3$ under the slacks are the dual values $3, 3$ with the sign flipped by the $-1$ multiplication ([[l05-duality#6. Reading the dual solution from the optimal tableau|Chapter 5, section 6]]).

### What a wrong ratio choice does

Suppose that in iteration 0 you'd let $x_1$ enter (ratio 6) instead of $x_2$ (ratio 3). The bottom row would become $(-6, -3, 0, 0 \mid 0) + 6 \times (1, 1, 0, -1 \mid 2) = (0, 3, 0, -6 \mid 12)$. The $+3$ under $x_2$ fails the minimisation test, so the tableau is no longer optimal, and the dual simplex has lost its footing (Claude).

**What just happened.** Here is the run as a list of points:

| Iteration | Point $(x_1, x_2)$ | Feasible? | $z$ |
|---|---|---|---|
| 0 | (0, 0) | no: violates both constraints | 0 |
| 1 | (0, 2) | no: violates $x_1 \ge 1$ | 6 |
| 2 | (1, 1) | yes | 9 |

Every point before the last is cheaper than anything feasible, so $z$ climbs (gets worse, for a min) until the point becomes feasible. The common confusion: thinking a rising cost means something went wrong. In the dual simplex it's exactly what should happen.

> [!question]- Check yourself: why did the starting tableau pass the optimality test?
> The bottom row starts as $-c_j$ under the decision variables and 0 under the slacks. For a minimisation, the test wants every entry $\le 0$, which holds exactly when every cost $c_j \ge 0$. With a negative cost somewhere, this start fails the test and the dual simplex can't be used (Claude).

**How the MAP asks this:** not as a computation in the papers checked. The course's follow-up questions on this example ask for the dual solution and complementary slackness, which [[l05-duality|Chapter 5]] covers.

*Sources: [LPR p113, p115–116], [W12 p76, p78–79]*

## 5. Re-optimising in branch-and-bound

[[l10-branch-and-bound|Chapter 10]] solves integer programs (LPs whose variables must be whole numbers) by **branch-and-bound**. It first solves the [[l02-lp-models-and-graphical-method#7. Finding the optimum by sliding the objective line|LP relaxation]], the same LP without the integer requirement. If that gives $x_1 = 2.5$, it splits the problem in two: one child adds $x_1 \le 2$, the other adds $x_1 \ge 3$. So each child is its parent plus one constraint, which is section 1's situation.

### Worked example: the subproblem $x_1 \le 2$

Problem P1: maximise $z = 2x_1 + x_2$ subject to $3x_1 - 5x_2 \le 0$ and $3x_1 + 5x_2 \le 15$, with slacks $x_3$, $x_4$. Two primal-simplex pivots give this optimal tableau:

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| | $c_j$ | 2 | 1 | 0 | 0 | |
| 2 | $x_1$ | 1 | 0 | 1/6 | 1/6 | 5/2 |
| 1 | $x_2$ | 0 | 1 | −1/10 | 1/10 | 3/2 |
| | $z_j - c_j$ | 0 | 0 | 7/30 | 13/30 | 13/2 |

So $x = (2.5, 1.5)$ and $z = 6.5$, and $x_1$ isn't an integer.

![[l06-branch-reopt.svg]]

**Add the row.** Subproblem P2 adds $x_1 \le 2$, so $x_1 + x_5 = 2$. With the shortcut: $(1, 0, 0, 0, 1 \mid 2) - 1 \times (1, 0, \tfrac16, \tfrac16, 0 \mid \tfrac52) = (0, 0, -\tfrac16, -\tfrac16, 1 \mid -\tfrac12)$.

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ ↓ | $x_4$ | $x_5$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| 2 | $x_1$ | 1 | 0 | 1/6 | 1/6 | 0 | 5/2 |
| 1 | $x_2$ | 0 | 1 | −1/10 | 1/10 | 0 | 3/2 |
| 0 | $x_5$ ← | 0 | 0 | **(−1/6)** | −1/6 | 1 | −1/2 |
| | $z_j - c_j$ | 0 | 0 | 7/30 | 13/30 | 0 | 13/2 |
| | ratio | — | — | 7/5 | 13/5 | — | |

**Dual simplex.** $x_5$ leaves. The ratios are $\tfrac{7}{30} / \tfrac16 = \tfrac75$ for $x_3$ and $\tfrac{13}{30} / \tfrac16 = \tfrac{13}{5}$ for $x_4$. The smaller is $\tfrac75$, so $x_3$ enters, and the pivot element is $-\tfrac16$.

- New $x_3$ row: the $x_5$ row divided by $-\tfrac16$ (times $-6$): $(0, 0, 1, 1, -6 \mid 3)$.
- $x_1$ row: subtract $\tfrac16$ times it: $(1, 0, \tfrac16, \tfrac16, 0 \mid \tfrac52) - (0, 0, \tfrac16, \tfrac16, -1 \mid \tfrac12) = (1, 0, 0, 0, 1 \mid 2)$.
- $x_2$ row: add $\tfrac{1}{10}$ times it: $(0, 1, -\tfrac{1}{10}, \tfrac{1}{10}, 0 \mid \tfrac32) + (0, 0, \tfrac{1}{10}, \tfrac{1}{10}, -\tfrac35 \mid \tfrac{3}{10}) = (0, 1, 0, \tfrac15, -\tfrac35 \mid \tfrac95)$.
- Bottom row: subtract $\tfrac{7}{30}$ times it: $(0, 0, \tfrac{7}{30}, \tfrac{13}{30}, 0 \mid \tfrac{13}{2}) - (0, 0, \tfrac{7}{30}, \tfrac{7}{30}, -\tfrac75 \mid \tfrac{7}{10}) = (0, 0, 0, \tfrac15, \tfrac75 \mid \tfrac{29}{5})$.

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| 2 | $x_1$ | 1 | 0 | 0 | 0 | 1 | 2 |
| 1 | $x_2$ | 0 | 1 | 0 | 1/5 | −3/5 | 9/5 |
| 0 | $x_3$ | 0 | 0 | 1 | 1 | −6 | 3 |
| | $z_j - c_j$ | 0 | 0 | 0 | 1/5 | 7/5 | 29/5 |

Feasible and optimal: P2's optimum is $x = (2, 1.8)$ with $z = 5.8$. Check: $2 \cdot 2 + \tfrac95 = \tfrac{29}{5}$. ✓ That's node 2 of the course's branch-and-bound tree, and the black dot in the figure. One pivot instead of a fresh solve.

> [!warning] A slip in the slides
> The slide's final tableau prints the bottom-row entry under $x_5$ as $7/3$. Its own $z_j$ row shows $7/5$, which is correct ($c_5 = 0$). See [[gaps]].

**The ratio test, seen in numbers.** Had $x_4$ entered (ratio $\tfrac{13}{5}$), the bottom row would get $\tfrac{13}{5}$ times the pivot row added. The entry under $x_3$ would become $\tfrac{7}{30} + \tfrac{13}{5} \cdot (-\tfrac16) = \tfrac{7}{30} - \tfrac{13}{30} = -\tfrac15$. Negative in a maximisation: optimality lost (Claude).

**What just happened.** Branching added one bound, which became one row, and one dual-simplex pivot gave the child's optimum. Branch-and-bound solvers re-optimise like this at every node. The common slip is to forget the slack's sign for a $\ge$ bound; the check question shows how.

> [!question]- Check yourself: the other branch, $x_1 \ge 3$
> Write $x_1 - x_5 = 3$ with surplus $x_5 \ge 0$. Multiply by $-1$ so $x_5$ gets a $+1$: $-x_1 + x_5 = -3$. To clear the $-1$ under $x_1$, *add* the $x_1$ row: $(-1, 0, 0, 0, 1 \mid -3) + (1, 0, \tfrac16, \tfrac16, 0 \mid \tfrac52) = (0, 0, \tfrac16, \tfrac16, 1 \mid -\tfrac12)$. $x_5$ must leave, but the row has no negative entry. So this subproblem is infeasible. That matches node 3 of the tree and the figure: P1's region never reaches $x_1 = 3$.

**How the MAP asks this:** the MAPs ask what happens to a subproblem (infeasible, integer or fractional optimum), usually on a drawn problem; [[l10-branch-and-bound|Chapter 10]] teaches that. This section is the algebra behind the picture.

*Sources: [W78 p22, p24–27]*

## 6. Re-optimising after a Gomory cut

From 2012 to 2020, 12 of the 14 papers on first-partial material ended with the same question. You get an integer program and the optimal tableau of its LP relaxation, which has a fractional value. You generate a Gomory cut from one row, then re-optimise with the dual simplex. Deriving the cut belongs to Chapter 11; here's just enough to do the re-optimising half.

### Just enough about the cut

The **fractional part** of a number is the number minus the largest integer below it (its floor). So the fractional part of $\tfrac83$ is $\tfrac23$, and the fractional part of $-\tfrac13$ is $-\tfrac13 - (-1) = \tfrac23$. Fractional parts are always between 0 and 1.

A **Gomory cut** takes one tableau row with a fractional $\hat b_i$. It requires the fractional parts of the row's nonbasic entries, times their variables, to add up to at least the fractional part of $\hat b_i$. Every integer solution satisfies it (Chapter 11 shows why), but the current LP optimum doesn't, because all its nonbasic variables are 0.

For re-optimising, two facts matter. The cut is already written in the nonbasic variables, so section 1's step 3 is free. And after multiplying it by $-1$ and adding a slack, its $\hat b_i$ is negative: a job for the dual simplex.

### Worked example: the October 2014 first partial, question 3.1

Maximise $z = 2x_1 + 5x_2$ subject to $x_1 + 4x_2 \le 8$ and $x_1 + x_2 \le 4$, with $x_1, x_2 \ge 0$ and integer. The optimal tableau of the LP relaxation is given:

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| | $c_j$ | 2 | 5 | 0 | 0 | |
| 2 | $x_1$ | 1 | 0 | −1/3 | 4/3 | 8/3 |
| 5 | $x_2$ | 0 | 1 | 1/3 | −1/3 | 4/3 |
| | $z_j - c_j$ | 0 | 0 | 1 | 1 | 12 |

The task is to cut from the first row ($x_1 = \tfrac83$) and re-optimise [EXAMS p63].

**The cut.** The $x_1$ row's nonbasic entries are $-\tfrac13$ and $\tfrac43$, with fractional parts $\tfrac23$ and $\tfrac13$. The fractional part of $\tfrac83$ is $\tfrac23$. So the cut is $\tfrac23 x_3 + \tfrac13 x_4 \ge \tfrac23$. Multiply by $-1$ and add a slack $x_5$: $-\tfrac23 x_3 - \tfrac13 x_4 + x_5 = -\tfrac23$. (In the original variables this is $x_1 + 3x_2 \le 6$, which cuts off $(\tfrac83, \tfrac43)$; Claude.)

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ ↓ | $x_4$ | $x_5$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| 2 | $x_1$ | 1 | 0 | −1/3 | 4/3 | 0 | 8/3 |
| 5 | $x_2$ | 0 | 1 | 1/3 | −1/3 | 0 | 4/3 |
| 0 | $x_5$ ← | 0 | 0 | **(−2/3)** | −1/3 | 1 | −2/3 |
| | $z_j - c_j$ | 0 | 0 | 1 | 1 | 0 | 12 |
| | ratio | — | — | 3/2 | 3 | — | |

**Dual simplex.** $x_5$ leaves. Ratios: $1 / \tfrac23 = \tfrac32$ for $x_3$ and $1 / \tfrac13 = 3$ for $x_4$, so $x_3$ enters. The official answer writes these ratios with their signs, $-\tfrac32$ and $-3$, and picks the one closest to zero: the same choice.

- New $x_3$ row: the $x_5$ row divided by $-\tfrac23$: $(0, 0, 1, \tfrac12, -\tfrac32 \mid 1)$.
- $x_1$ row: add $\tfrac13$ times it: $(1, 0, -\tfrac13, \tfrac43, 0 \mid \tfrac83) + (0, 0, \tfrac13, \tfrac16, -\tfrac12 \mid \tfrac13) = (1, 0, 0, \tfrac32, -\tfrac12 \mid 3)$.
- $x_2$ row: subtract $\tfrac13$ times it: $(0, 1, \tfrac13, -\tfrac13, 0 \mid \tfrac43) - (0, 0, \tfrac13, \tfrac16, -\tfrac12 \mid \tfrac13) = (0, 1, 0, -\tfrac12, \tfrac12 \mid 1)$.
- Bottom row: subtract 1 times it: $(0, 0, 1, 1, 0 \mid 12) - (0, 0, 1, \tfrac12, -\tfrac32 \mid 1) = (0, 0, 0, \tfrac12, \tfrac32 \mid 11)$.

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| 2 | $x_1$ | 1 | 0 | 0 | 3/2 | −1/2 | 3 |
| 5 | $x_2$ | 0 | 1 | 0 | −1/2 | 1/2 | 1 |
| 0 | $x_3$ | 0 | 0 | 1 | 1/2 | −3/2 | 1 |
| | $z_j - c_j$ | 0 | 0 | 0 | 1/2 | 3/2 | 11 |

Feasible and optimal: $x = (3, 1)$ with $z = 11$. Both values are integers, so this is also the integer program's optimum. Check: $2 \cdot 3 + 5 \cdot 1 = 11$, and $3 + 4 = 7 \le 8$, $3 + 1 = 4 \le 4$. ✓ The official handwritten answer has the same cut and the same final solution and value [EXAMS p63]. (Its entry under $x_5$ in the $x_1$ row reads $\tfrac12$ where the recomputation gives $-\tfrac12$; PDF comment markers partly cover it.)

**What just happened.** The cut arrived ready-made in the nonbasic variables with a negative right-hand side. One dual-simplex pivot later the LP optimum was an integer point. It isn't always this quick: one cut may leave a fractional optimum, and then you'd cut again (Chapter 11).

> [!question]- Check yourself: the November 2012 first partial, question 3.1
> The LP is a *minimisation*, $\min -x_2$. After adding the cut, the tableau has bottom row $(0, 0, -\tfrac14, -\tfrac14, 0 \mid -\tfrac32)$ and the new row $x_5$: $(0, 0, -\tfrac14, -\tfrac14, 1 \mid -\tfrac12)$. The other rows are $x_1$: $(1, 0, \tfrac16, -\tfrac16, 0 \mid 1)$ and $x_2$: $(0, 1, \tfrac14, \tfrac14, 0 \mid \tfrac32)$. Which variable enters, and what's the new solution?
>
> *Answer (official, with Claude's comments):* $x_5$ leaves. The ratios are $\tfrac14 / \tfrac14 = 1$ for both $x_3$ and $x_4$, a tie; the official answer picks $x_3$. The new $x_3$ row is $(0, 0, 1, 1, -4 \mid 2)$. Then $x_1$ row $(1, 0, 0, -\tfrac13, \tfrac23 \mid \tfrac23)$, $x_2$ row $(0, 1, 0, 0, 1 \mid 1)$, bottom row $(0, 0, 0, 0, -1 \mid -1)$. All entries $\le 0$ (min) and all $\hat b_i \ge 0$, so $x = (\tfrac23, 1)$ with $z = -1$ [EXAMS p5]. Claude: $x_1$ is still fractional, but the 0 under the nonbasic $x_4$ means multiple optima. The optimal edge, $x_2 = 1$ with $\tfrac23 \le x_1 \le \tfrac43$, contains the integer point (1, 1), so $z = -1$ is also the integer optimum.

**How the MAP asks this:** this full open question hasn't appeared since the MAPs began in 2022. The MAPs ask cut questions in short form (Chapter 11) and the one-line "when is the dual simplex used?" of section 2. Learn the mechanics well enough to recognise them; don't drill them.

*Sources: [EXAMS p5, p36–37, p63, p76]*

## Putting it together

This is Exercises 9 and 10 of the Weeks 1–2 set, continuing Chapter 4's [[l04-simplex-tableau#Putting it together|Exercise 6]]. Exercise 6 maximises $z = x_1 + x_2 + x_3$ subject to $x_1 + x_2 + x_3 \le 4$, $x_1 \le 2$, $x_3 \le 3$ and $3x_2 + x_3 \le 6$, with slacks $x_4$ to $x_7$. Its optimum is $x = (2, 2, 0)$ with $z = 4$. Now add $x_1 + x_2 \le 2$: what happens to the optimal solution (Exercise 9)? Re-optimise with the dual simplex (Exercise 10). Try it before opening the solution.

> [!note]- Claude-written solution (verified 2026-12-05 with an exact-fraction script)
> **Check the old optimum.** $x_1 + x_2 = 2 + 2 = 4 > 2$, so it's cut off.
>
> **Add the row.** Give the new constraint slack $x_8$: $(1, 1, 0, 0, 0, 0, 0, 1 \mid 2)$. Exercise 6's final tableau has basic $x_2$, $x_1$, $x_6$, $x_7$. Subtract the $x_1$ row $(1, 0, 0, 0, 1, 0, 0, 0 \mid 2)$ and the $x_2$ row $(0, 1, 1, 1, -1, 0, 0, 0 \mid 2)$:
>
> $$(1, 1, 0, 0, 0, 0, 0, 1 \mid 2) - (1, 0, 0, 0, 1, 0, 0, 0 \mid 2) - (0, 1, 1, 1, -1, 0, 0, 0 \mid 2) = (0, 0, -1, -1, 0, 0, 0, 1 \mid -2).$$
>
> | $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ ↓ | $x_4$ | $x_5$ | $x_6$ | $x_7$ | $x_8$ | $\hat b_i$ |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 1 | $x_2$ | 0 | 1 | 1 | 1 | −1 | 0 | 0 | 0 | 2 |
> | 1 | $x_1$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 |
> | 0 | $x_6$ | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 3 |
> | 0 | $x_7$ | 0 | 0 | −2 | −3 | 3 | 0 | 1 | 0 | 0 |
> | 0 | $x_8$ ← | 0 | 0 | **(−1)** | −1 | 0 | 0 | 0 | 1 | −2 |
> | | $z_j - c_j$ | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 4 |
> | | ratio | — | — | 0/1 = 0 | 1/1 = 1 | — | — | — | — | |
>
> **Dual simplex.** $x_8$ leaves. Negative entries under $x_3$ and $x_4$, with ratios 0 and 1, so $x_3$ enters. Pivot on the $-1$:
>
> - New $x_3$ row: $(0, 0, 1, 1, 0, 0, 0, -1 \mid 2)$.
> - $x_2$ row: subtract it: $(0, 1, 0, 0, -1, 0, 0, 1 \mid 0)$.
> - $x_1$ row: its $x_3$ entry is 0, unchanged.
> - $x_6$ row: subtract it: $(0, 0, 0, -1, 0, 1, 0, 1 \mid 1)$.
> - $x_7$ row: add 2 times it: $(0, 0, 0, -1, 3, 0, 1, -2 \mid 4)$.
> - Bottom row: its $x_3$ entry is 0, so it doesn't change: $(0, 0, 0, 1, 0, 0, 0, 0 \mid 4)$.
>
> | $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $x_7$ | $x_8$ | $\hat b_i$ |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 1 | $x_2$ | 0 | 1 | 0 | 0 | −1 | 0 | 0 | 1 | 0 |
> | 1 | $x_1$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 |
> | 0 | $x_6$ | 0 | 0 | 0 | −1 | 0 | 1 | 0 | 1 | 1 |
> | 0 | $x_7$ | 0 | 0 | 0 | −1 | 3 | 0 | 1 | −2 | 4 |
> | 1 | $x_3$ | 0 | 0 | 1 | 1 | 0 | 0 | 0 | −1 | 2 |
> | | $z_j - c_j$ | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 4 |
>
> **Optimal and feasible:** $x = (2, 0, 2)$ with $z = 4$. Check: $\sum c_B \hat b_i = 0 + 2 + 2 = 4$. ✓
>
> **The effect (Exercise 9).** The optimal value doesn't change: still 4. Only the plan moves, from (2, 2, 0) to (2, 0, 2). That's because Exercise 6 had multiple optima, and some of them, like (2, 0, 2), already satisfy $x_1 + x_2 \le 2$. The ratio of 0 shows it: the bottom row moved by 0 times the pivot row, so $z$ stayed put. The zeros under the nonbasic $x_5$ and $x_8$ say there are still other optima, such as (1, 1, 2).

*Sources: [W12 p99–102], [LPR p114]*

## Key takeaways

- To add a constraint to an optimal tableau: check the old optimum; if it's violated, add a slack, rewrite the row in the nonbasic variables (subtract multiples of the basic rows), and append it. Its $\hat b_i$ comes out negative.
- Primal simplex: feasible but not optimal. Dual simplex: optimal but infeasible. That one sentence answers the MAP multiple choice.
- Dual simplex iteration: a row with negative $\hat b_i$ leaves; among its negative entries, the smallest $\lvert z_j - c_j \rvert / \lvert \text{entry} \rvert$ enters; pivot as usual; stop when every $\hat b_i \ge 0$.
- A leaving row with no negative entry means the LP is infeasible: that's how a branch-and-bound subproblem is found empty.
- $z$ never improves during the dual simplex; usually it gets worse at each step. That's normal: you start from a point that was too good to be feasible.
- A minimisation with non-negative costs and $\ge$ constraints can start directly with the dual simplex (multiply the rows by $-1$).
- Branching bounds and Gomory cuts are both "one more row", re-optimised the same way.

## Words to know

| Term | Meaning |
|---|---|
| re-optimising | Finding the new optimum after a change, starting from the old optimal tableau instead of from scratch |
| optimal but infeasible | A tableau that passes the optimality test but has a negative $\hat b_i$: where the dual simplex starts |
| feasible tableau | A tableau with every $\hat b_i \ge 0$, so its basic solution satisfies all constraints |
| primal simplex method | The simplex method of Chapters 3–4: keeps the tableau feasible and works toward the optimality test |
| dual simplex method | Keeps the optimality test satisfied and works toward feasibility; leaving row first, then entering column |
| dual ratio test | Over the negative entries of the leaving row, the smallest $\lvert z_j - c_j \rvert / \lvert \text{entry} \rvert$ picks the entering variable |
| branch-and-bound | [[l10-branch-and-bound\|Chapter 10]]'s method for integer programs: split on a fractional variable into subproblems with an extra bound each |
| fractional part | A number minus its floor; always between 0 and 1 (for example, $-\tfrac13$ has fractional part $\tfrac23$) |
| Gomory cut | A constraint built from a tableau row's fractional parts; every integer solution satisfies it, the current LP optimum doesn't (Chapter 11) |

## What to skip

- **Notation.** The general dual simplex tableau in symbols (with $-a_{ij}$, $-b_i$ and index sets) and the pseudocode. Know the rules and be able to pivot; the notation is never asked.
- **Starting from a tableau that's neither feasible nor optimal.** The course doesn't teach a method for it (big-M and two-phase are only named), and no paper checked asks for it.

## Practice

- **Warm-up:** the check questions in sections 1 and 3 (adding $x_2 \le 2$), and section 5's infeasible branch.
- **Full run:** Exercises 9–10 in [[l06-dual-simplex-and-reoptimisation#Putting it together]] [W12 p101–102].
- **Past MAP, multiple choice.** Besides [[map1-2024-10-04#II.1|October 2024]] (section 2), two more papers ask the same idea (paper pages: [[map1-2022-10-17#II.1|October 2022]], [[final-2021-11-25#II.5|November 2021]]):

> [!question] Past MAP: October 2022, MAP 1, question II.1 (1.5 points)
> Which statements about linear programming are correct? (a) The primal simplex is used when the solution is feasible but not optimal. (b) The dual simplex is used when the solution is feasible but not optimal. (c) The primal simplex is used when the solution is optimal but not feasible. (d) The dual simplex is used when the solution is optimal but not feasible.

> [!success]- Official answer
>
> *Source: [EXAMS p215]*
>
> **Answer: (a) and (d).** *Why (Claude):* that's section 2's table; (b) and (c) swap the two methods.

> [!question] Past exam: November 2021, question II.5 (1 point)
> When is a dual simplex algorithm used? (a) When the problem satisfies the feasibility condition. (b) When the optimality condition doesn't hold. (c) When the problem is unbounded. (d) When the optimality condition holds but the solution is infeasible.

> [!success]- Official answer
>
> *Source: [EXAMS p201]*
>
> **Answer: (d).** *Why (Claude):* (a) and (b) together describe the primal simplex's situation. (c) is wrong: unboundedness is detected by the primal simplex (Chapter 4), while a dual simplex dead end means infeasibility.

- **Older open questions (re-optimisation half only; the cut itself is Chapter 11):**
  - November 2013 first partial, question 3.1 [EXAMS p36–37]: max $x_1 + x_2$, cut from the $x_2 = \tfrac{41}{12}$ row, one pivot ($x_5$ enters). Official answer typed. Claude: its new value of $x_3$ is printed as $\tfrac{1357}{276}$; recomputed it's $\tfrac{111}{23}$ ($= \tfrac{1332}{276}$). The other values ($x_1 = \tfrac{108}{23}$, $x_2 = \tfrac{79}{23}$, $x_5 = \tfrac{10}{23}$, $z = \tfrac{187}{23}$) check out.
  - January 2014 re-do, question 3.1 [EXAMS p51]: max $-2x_1 + 3x_2$, cut from the $x_2 = \tfrac45$ row. Handwritten answer. Claude: the cut's coefficient on $x_1$ should be $-\tfrac25$ (the fractional part of $-\tfrac35$ is $\tfrac25$), not the $-\tfrac{12}{5}$ written. With the correct cut the dual simplex needs *two* pivots ($x_1$ enters, then $x_3$ goes negative and $x_4$ enters), ending at $x = (1, 1)$, $z = 1$, an integer point. Good practice for a second iteration.
  - January 2015 re-do, question 3.1 [EXAMS p76]: the same instance as section 6's worked example, with no answer printed. Use section 6 as the answer.
  - The 2015–2020 first partials and re-dos repeat this format on scanned pages; [[l11-cutting-planes-and-preprocessing|Chapter 11]] collects them.

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. A new constraint arrives | LPR p111–112 · W12 p74–75 |
| 2. Optimal but infeasible | LPR p112–114 · W12 p75–77 · W78 p24 |
| 3. The dual simplex method | LPR p112, p114 · W12 p75, p77 |
| 4. Starting from scratch | LPR p113, p115–116 · W12 p76, p78–79 |
| 5. Branch-and-bound | W78 p22, p24–27 |
| 6. Gomory cut | EXAMS p5, p36–37, p63, p76 |
| Putting it together | W12 p99–102 |
| Skipped (see What to skip) | LPR p113–114 (general tableau, pseudocode) · W12 p76–77 |
