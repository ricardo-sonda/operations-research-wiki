---
title: "Chapter 4 · The simplex tableau"
type: lecture
chapter: 4
sources: [LPR, W12, W34, W910, EXR, LPSOL, EXAMS]
map: 1
tier: must
hours: 2.5
topics: []
tags: [lecture, linear-programming]
updated: 2026-11-29
---

> [!abstract] In this chapter
> The **tableau** is the simplex method of [[l03-simplex-method|Chapter 3]] written as a grid of numbers. It's the form the exams use, and later chapters hand you tableaus to build on. You'll learn to compute one, and even more importantly to *read* one: the solution, the special cases, and what each resource is worth. MAP 1. Time: about 2.5 hours.

## Before you start

- **All of Chapter 3.** Read [[l03-simplex-method|Chapter 3]] first, especially [[l03-simplex-method#5. Simplex steps, in plain algebra|section 5]]. This chapter redoes the same EERT-GIF example, so you can compare every number with the dictionaries there.

## What you'll be able to do

- Set up the starting tableau for an LP with $\le$ constraints, and pivot it by hand to the optimum.
- Read a final tableau: the solution, the objective value, which constraints are binding, and the shadow prices.
- Decide whether a tableau is optimal, for a maximisation and for a minimisation.
- Spot multiple optima, an unbounded problem and a degenerate corner.
- Answer multiple-choice questions about a tableau you're given.

## 1. How to read a tableau

Writing out dictionaries means copying the same variable names again and again. A tableau keeps only the numbers, with one row per constraint. It's the same calculation, laid out so you can do it quickly and check it.

Here's the starting tableau for EERT-GIF, at corner A (nothing produced). Three marks show the first move, which section 2 explains: ↓ marks the entering column, ← marks the leaving row, and the bold number in brackets is where they cross.

| $c_B$ | Basis | $x_1$ | $x_2$ ↓ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $\hat b_i$ | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| | $c_j$ | 3 | 4 | 0 | 0 | 0 | 0 | | |
| 0 | $x_3$ | 2 | 1 | 1 | 0 | 0 | 0 | 18 | 18/1 = 18 |
| 0 | $x_4$ | 1 | 2 | 0 | 1 | 0 | 0 | 15 | 15/2 = 7.5 |
| 0 | $x_5$ | 1 | 0 | 0 | 0 | 1 | 0 | 8 | — |
| 0 | $x_6$ ← | 0 | **(1)** | 0 | 0 | 0 | 1 | 6 | 6/1 = 6 |
| | $z_j$ | 0 | 0 | 0 | 0 | 0 | 0 | | |
| | $z_j - c_j$ | −3 | −4 | 0 | 0 | 0 | 0 | 0 | |

Read it from the top:

- The **$c_j$ row** holds each variable's profit coefficient. Slack variables earn nothing, so they get 0.
- Each **constraint row** holds the coefficients of one slack-form equation from Chapter 3. Its right-hand column, $\hat b_i$ ("b-hat"), is the current value of that row's basic variable.
- The **Basis column** names the basic variable of each row.
- The **$c_B$ column** repeats that basic variable's profit coefficient.
- The **$z_j$ row** is computed: multiply column $j$ by the $c_B$ column and add. For example, $z_1 = 0 \cdot 2 + 0 \cdot 1 + 0 \cdot 1 + 0 \cdot 0 = 0$.
- The **$z_j - c_j$ row** subtracts the $c_j$ row from the $z_j$ row. Its bottom-right cell holds the current objective value $z$.

The entries of the $z_j - c_j$ row are the variables' **reduced cost**. The name sounds technical, but the idea is simple. Think of $c_j$ as what one unit of $x_j$ earns directly. Think of $z_j$ as what you *lose* from the current basic variables when you squeeze in one unit of $x_j$, because they must change to make room (column $j$ says by how much). So $z_j - c_j$ is how much $z$ drops when you bring in one unit of $x_j$. If it's negative, $z$ rises, so bringing $x_j$ in pays off.

Here's a concrete case from section 2. At corner B, column $x_6$ has a 1 in the $x_2$ row. So one unit of $x_6$ (one idle Robot 2 hour) pushes $x_2$ down by 1, which loses its profit of 4: that's $z_6 = 4$. Since $c_6 = 0$, the reduced cost is $z_6 - c_6 = 4$, and bringing $x_6$ in would lower $z$ by 4.

> [!tip] Claude's take: the bottom row is just the $z$ line of the dictionary
> The reduced costs are the dictionary's $z$-line coefficients with the sign flipped. Here, $-3$ and $-4$ are the $+3x_1$ and $+4x_2$ of $z = 3x_1 + 4x_2$. That's because the bottom row stores the objective as an equation with everything on the left: $z - 3x_1 - 4x_2 = 0$. Seeing it as one more equation also explains why section 2 pivots it exactly like a constraint row.

*Sources: [LPR p54, p59, p67]*

## 2. The three rules, and a full run

### The rules of one iteration

1. **Pricing (who enters).** If every $z_j - c_j \ge 0$, stop: the tableau is optimal. Otherwise, the entering variable is the one with the most negative $z_j - c_j$ (Dantzig's rule). Here that's $x_2$, with $-4$.
2. **Ratio test (who leaves).** For every row with a *positive* entry in the entering column, divide $\hat b_i$ by that entry. The row with the smallest ratio leaves. The entry where that row and the entering column cross is the **pivot element**. Here the ratios are 18, 7.5 and 6, so $x_6$ leaves, and the pivot element is the 1 in bold.
3. **Pivoting (rewrite).** The goal is to make the entering column look like a basic variable's column: 1 in the pivot row and 0 everywhere else. Then the new values can be read straight from the $\hat b_i$ column again.
   - Divide the pivot row by the pivot element, so the pivot element becomes 1.
   - For every other row, including the $z_j - c_j$ row: new row = old row − (that row's entry in the entering column) × new pivot row. This puts a 0 in the entering column.
   - Write the entering variable and its $c_j$ into the Basis and $c_B$ columns of the pivot row.
   - Recompute the $z_j$ row from the new $c_B$ column. It must equal the pivoted bottom row plus the $c_j$ row, which is a free check.

Rows with a zero or negative entry in the entering column are skipped in the ratio test. In dictionary terms, those are lines where the entering variable doesn't appear, or where it makes the basic variable *grow*. Such a variable can never hit zero, so it can't limit the step.

After each pivot, do one check: multiply each basic variable's value $\hat b_i$ by its profit $c_B$ and add them up, $\sum c_B \hat b_i$. The total must equal the $z$ in the bottom-right cell.

### Iteration 1: from A to B

The pivot element is already 1, so the new $x_2$ row is the old $x_6$ row: $(0,\ 1,\ 0,\ 0,\ 0,\ 1 \mid 6)$. Now clear the rest of the $x_2$ column:

- $x_3$ row: $(2, 1, 1, 0, 0, 0 \mid 18) - 1 \times (0, 1, 0, 0, 0, 1 \mid 6) = (2, 0, 1, 0, 0, -1 \mid 12)$
- $x_4$ row: $(1, 2, 0, 1, 0, 0 \mid 15) - 2 \times (0, 1, 0, 0, 0, 1 \mid 6) = (1, 0, 0, 1, 0, -2 \mid 3)$
- $x_5$ row: its $x_2$ entry is 0, so it stays $(1, 0, 0, 0, 1, 0 \mid 8)$.
- $z_j - c_j$ row: its entry is $-4$, so subtract $(-4)\times$, which means adding 4 times the pivot row: $(-3, -4, 0, 0, 0, 0 \mid 0) + 4 \times (0, 1, 0, 0, 0, 1 \mid 6) = (-3, 0, 0, 0, 0, 4 \mid 24)$

| $c_B$ | Basis | $x_1$ ↓ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $\hat b_i$ | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| 0 | $x_3$ | 2 | 0 | 1 | 0 | 0 | −1 | 12 | 12/2 = 6 |
| 0 | $x_4$ ← | **(1)** | 0 | 0 | 1 | 0 | −2 | 3 | 3/1 = 3 |
| 0 | $x_5$ | 1 | 0 | 0 | 0 | 1 | 0 | 8 | 8/1 = 8 |
| 4 | $x_2$ | 0 | 1 | 0 | 0 | 0 | 1 | 6 | — |
| | $z_j$ | 0 | 4 | 0 | 0 | 0 | 4 | | |
| | $z_j - c_j$ | −3 | 0 | 0 | 0 | 0 | 4 | 24 | |

This is corner B: $x_2 = 6$ and $z = 24$. Check: only $x_2$ has a non-zero profit, so $\sum c_B \hat b_i = 4 \times 6 = 24$. ✓ Now only $x_1$ has a negative reduced cost, so it enters. The smallest ratio is 3, so $x_4$ leaves.

### Iteration 2: from B to C

- New $x_1$ row: the old $x_4$ row divided by 1, $(1, 0, 0, 1, 0, -2 \mid 3)$.
- $x_3$ row: $(2, 0, 1, 0, 0, -1 \mid 12) - 2 \times (1, 0, 0, 1, 0, -2 \mid 3) = (0, 0, 1, -2, 0, 3 \mid 6)$
- $x_5$ row: $(1, 0, 0, 0, 1, 0 \mid 8) - 1 \times (1, 0, 0, 1, 0, -2 \mid 3) = (0, 0, 0, -1, 1, 2 \mid 5)$
- $x_2$ row: its $x_1$ entry is 0, so it's unchanged.
- $z_j - c_j$ row: the entry is $-3$, so again subtracting $(-3)\times$ means adding: $(-3, 0, 0, 0, 0, 4 \mid 24) + 3 \times (1, 0, 0, 1, 0, -2 \mid 3) = (0, 0, 0, 3, 0, -2 \mid 33)$

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ ↓ | $\hat b_i$ | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| 0 | $x_3$ ← | 0 | 0 | 1 | −2 | 0 | **(3)** | 6 | 6/3 = 2 |
| 3 | $x_1$ | 1 | 0 | 0 | 1 | 0 | −2 | 3 | — (negative) |
| 0 | $x_5$ | 0 | 0 | 0 | −1 | 1 | 2 | 5 | 5/2 = 2.5 |
| 4 | $x_2$ | 0 | 1 | 0 | 0 | 0 | 1 | 6 | 6/1 = 6 |
| | $z_j$ | 3 | 4 | 0 | 3 | 0 | −2 | | |
| | $z_j - c_j$ | 0 | 0 | 0 | 3 | 0 | −2 | 33 | |

This is corner C. Check: $\sum c_B \hat b_i = 3 \times 3 + 4 \times 6 = 33$. ✓ Now $x_6$ enters with $-2$. The $x_1$ row has $-2$ in that column, so it's skipped. The smallest ratio is 2, so $x_3$ leaves, and the pivot element is 3.

### Iteration 3: from C to D

- New $x_6$ row: the old $x_3$ row divided by 3, $(0, 0, \tfrac13, -\tfrac23, 0, 1 \mid 2)$.
- $x_1$ row: its entry is $-2$, so add 2 times the new $x_6$ row: $(1, 0, 0, 1, 0, -2 \mid 3) + 2 \times (0, 0, \tfrac13, -\tfrac23, 0, 1 \mid 2) = (1, 0, \tfrac23, -\tfrac13, 0, 0 \mid 7)$
- $x_5$ row: $(0, 0, 0, -1, 1, 2 \mid 5) - 2 \times (0, 0, \tfrac13, -\tfrac23, 0, 1 \mid 2) = (0, 0, -\tfrac23, \tfrac13, 1, 0 \mid 1)$
- $x_2$ row: $(0, 1, 0, 0, 0, 1 \mid 6) - 1 \times (0, 0, \tfrac13, -\tfrac23, 0, 1 \mid 2) = (0, 1, -\tfrac13, \tfrac23, 0, 0 \mid 4)$
- $z_j - c_j$ row: $(0, 0, 0, 3, 0, -2 \mid 33) + 2 \times (0, 0, \tfrac13, -\tfrac23, 0, 1 \mid 2) = (0, 0, \tfrac23, \tfrac53, 0, 0 \mid 37)$

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|---|
| 0 | $x_6$ | 0 | 0 | 1/3 | −2/3 | 0 | 1 | 2 |
| 3 | $x_1$ | 1 | 0 | 2/3 | −1/3 | 0 | 0 | 7 |
| 0 | $x_5$ | 0 | 0 | −2/3 | 1/3 | 1 | 0 | 1 |
| 4 | $x_2$ | 0 | 1 | −1/3 | 2/3 | 0 | 0 | 4 |
| | $z_j$ | 3 | 4 | 2/3 | 5/3 | 0 | 0 | |
| | $z_j - c_j$ | 0 | 0 | 2/3 | 5/3 | 0 | 0 | 37 |

Every reduced cost is now $\ge 0$, so this tableau is optimal: corner D, $z = 37$. Check: $3 \times 7 + 4 \times 4 = 37$. ✓

Compare it with the final dictionary in Chapter 3. Each row carries the same numbers as one dictionary line, with the signs of the nonbasic columns flipped. For example, the $x_6$ row says $x_6 + \tfrac13 x_3 - \tfrac23 x_4 = 2$, which is the dictionary's $x_6 = 2 - \tfrac13 x_3 + \tfrac23 x_4$.

**What just happened.** Pricing, ratio test, pivot, repeated three times. Two habits catch most mistakes: check $\sum c_B \hat b_i$ against $z$ after every pivot, and check that every $\hat b_i$ is still $\ge 0$. If one goes negative, you picked the wrong leaving row.

> [!question]- Check yourself: in the tableau at corner B, why is the $x_2$ row skipped in the ratio test?
> Its entry in the entering column ($x_1$) is 0. In dictionary terms, $x_2 = 6 - x_6$ doesn't involve $x_1$, so making more Model 1 implants never pushes $x_2$ towards zero. It can't limit how far $x_1$ grows.

> [!question]- Check yourself: redo Chapter 3's small example as a tableau
> Maximise $x_1 + 2x_2$ subject to $x_1 + x_2 \le 6$, $x_2 \le 3$, $x_1, x_2 \ge 0$, with slacks $x_3$ and $x_4$.
>
> *Answer:* The starting reduced costs are $(-1, -2, 0, 0)$, so $x_2$ enters. The ratios are 6 and 3, so $x_4$ leaves. After the pivot, the reduced costs are $(-1, 0, 0, 2)$ with $z = 6$. Then $x_1$ enters, the only ratio is $3/1$, and $x_3$ leaves. The final tableau has $x_1 = 3$, $x_2 = 3$, reduced costs $(0, 0, 1, 1)$ and $z = 9$.

**How the MAP asks this:** sometimes as part of a bigger question. For example, the 2013 final's bi-objective simplex question starts by running a full simplex for the first objective [EXAMS p27] ([[l15-multi-objective-optimisation#Putting it together|Chapter 15]]). More often, a question hands you an optimal tableau to build on: a Gomory cut from one of its rows (Chapter 11), or a new constraint added and re-optimised ([[l06-dual-simplex-and-reoptimisation|Chapter 6]]).

*Sources: [LPR p59–61, p63–68, p71], [W12 p65–68]*

## 3. Reading the final tableau

The optimal tableau tells you much more than the answer. This is where the method stops being arithmetic and becomes useful to a manager.

### The plan

Basic variables take their $\hat b_i$ values, and nonbasic variables are zero. So $x_1 = 7$ and $x_2 = 4$: make 7 Model 1 and 4 Model 2 implants per day. The optimal value is $z = 37$. Profit was measured in tens of euros, so that's 370 € per day.

> [!warning] A slip in the slides
> The interpretation slide calls the optimum "37 Euros". Because the profits were divided by 10 at the start, the real daily profit is 370 €. See [[gaps]].

### Which resources are used up

The slack variables tell you what's left. $x_3 = 0$ and $x_4 = 0$ (both nonbasic), so all the silicone and all the machine hours are used.

A constraint that holds with equality like this is a **binding constraint**: there's no slack left. The resource behind a binding constraint is called a **scarce resource**. Silicone and machine time are scarce here.

Meanwhile $x_5 = 1$ and $x_6 = 2$: Robot 1 has 1 idle hour and Robot 2 has 2. Their constraints aren't binding. A resource with spare capacity like this is an **abundant resource**.

### What one more unit would be worth

Suppose you could get one extra unit of silicone, 19 instead of 18. What would it add to the profit? The final tableau answers that without re-solving.

Here's why. In the original equation, $2x_1 + x_2 + x_3 = 18$, the silicone actually used is $2x_1 + x_2 = 18 - x_3$. With 19 units available, a plan can use $2x_1 + x_2 = 19$, which is the original equation with $x_3 = -1$. So an extra unit of silicone acts exactly like setting $x_3 = -1$ in the final dictionary $z = 37 - \tfrac23 x_3 - \tfrac53 x_4$. That gives $z = 37 + \tfrac23$.

So one extra unit of silicone is worth $\tfrac23$ in scaled units, which is $\tfrac23 \times 10$ € ≈ 6.67 €. That number is the resource's **shadow price**: how much the optimal objective rises per extra unit of a constraint's right-hand side. You can read it straight from the tableau: it's the reduced cost under that constraint's slack column.

The same reading gives $\tfrac53$ (about 16.67 €) for one extra machine hour. The robots' slack columns show 0: more idle robot time is worth nothing, because some is already left over. Chapter 5 (duality) builds the theory behind these numbers.

> [!question]- Check yourself: what's the most EERT-GIF should pay to rent one extra machine hour per day?
> The machine's shadow price is $\tfrac53$ in scaled units, so about $\tfrac53 \times 10$ € ≈ 16.67 € per hour. Paying less than that raises profit. *Claude's check that the same corner stays optimal:* set $x_4 = -1$ in the final dictionary. Every basic variable stays positive ($x_6 = \tfrac43$, $x_1 = \tfrac{20}{3}$, $x_5 = \tfrac43$, $x_2 = \tfrac{14}{3}$), and $z$ rises to $37 + \tfrac53$. How far such changes can go before the corner changes is a sensitivity question; [[l05-duality|Chapter 5]] gives the range for silicone.

**How the MAP asks this:** questions on binding constraints and shadow prices belong to duality (Chapter 5). The multiple-choice practice in section 6 asks you to read them off a tableau.

*Sources: [LPR p61, p82, p99–100], [W34 p22–24, p27]*

## 4. When things go differently: the special cases

So far the method found one clean optimum. Sometimes a tableau tells you something else. You read it from the $z_j - c_j$ row and the $\hat b_i$ column:

| What you see in a tableau (maximisation) | What it means |
|---|---|
| All $z_j - c_j \ge 0$, and every nonbasic variable has $z_j - c_j > 0$ | The optimum is **unique** |
| All $z_j - c_j \ge 0$, but a nonbasic variable has $z_j - c_j = 0$ (and no basic variable is 0) | **Multiple optima**: usually, pivoting that variable in reaches another corner with the same $z$ |
| Some $z_j - c_j < 0$, but its column has no positive entry | The problem is **unbounded**: $z$ can grow forever |
| A basic variable with $\hat b_i = 0$ | The corner is degenerate (Chapter 3) |
| The optimum produces nothing: every decision variable is 0 | Usually a sign that the model is wrong |

### Multiple optima: a whole edge is optimal

*Claude's example.* Keep the EERT-GIF constraints but change the profits to $z = 2x_1 + x_2$. Running the simplex method (entering $x_1$, then $x_2$) ends at corner E = (8, 2) with this final tableau:

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ ↓ | $x_6$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|---|
| 1 | $x_2$ | 0 | 1 | 1 | 0 | −2 | 0 | 2 |
| 0 | $x_4$ ← | 0 | 0 | −2 | 1 | **(3)** | 0 | 3 |
| 2 | $x_1$ | 1 | 0 | 0 | 0 | 1 | 0 | 8 |
| 0 | $x_6$ | 0 | 0 | −1 | 0 | 2 | 1 | 4 |
| | $z_j - c_j$ | 0 | 0 | 1 | 0 | 0 | 0 | 18 |

Every reduced cost is $\ge 0$, so E is optimal with $z = 18$. But the nonbasic $x_5$ has reduced cost 0: bringing it in costs nothing. Its ratio test picks $x_4$ (ratio $3/3 = 1$), and one pivot lands on corner D = (7, 4), with $z = 2 \times 7 + 4 = 18$ again.

The picture explains it. The new profit lines $2x_1 + x_2 = \text{const}$ run parallel to the silicone edge $2x_1 + x_2 = 18$ between D and E. Sliding the profit line outwards, the last thing it touches is that whole edge. So D, E and every point between them are optimal.

### Unboundedness, in a tiny example

*Claude's example.* Maximise $z = x_1 + x_2$ subject to $x_1 - x_2 \le 1$ and $x_1, x_2 \ge 0$, with slack $x_3$.

| $c_B$ | Basis | $x_1$ ↓ | $x_2$ | $x_3$ | $\hat b_i$ |
|---|---|---|---|---|---|
| | $c_j$ | 1 | 1 | 0 | |
| 0 | $x_3$ ← | **(1)** | −1 | 1 | 1 |
| | $z_j - c_j$ | −1 | −1 | 0 | 0 |

Both reduced costs are $-1$, a tie. Dantzig's rule doesn't say how to break ties. A common convention is to pick the lowest index (Claude), so $x_1$ enters. The only ratio is $1/1$, so $x_3$ leaves:

| $c_B$ | Basis | $x_1$ | $x_2$ ↓ | $x_3$ | $\hat b_i$ |
|---|---|---|---|---|---|
| 1 | $x_1$ | 1 | −1 | 1 | 1 |
| | $z_j$ | 1 | −1 | 1 | |
| | $z_j - c_j$ | 0 | −2 | 1 | 1 |

Now $x_2$ should enter ($-2$), but its column has no positive entry, so there's no ratio to compute. That's the signal for unboundedness. In dictionary form, $x_1 = 1 + x_2 - x_3$. As $x_2$ grows, $x_1$ grows with it, nothing ever hits zero, and $z = 1 + 2x_2$ climbs forever. In a real model this almost always means a constraint is missing (Claude).

### Which problems can you start this way?

This version of the simplex method starts at the origin, with all slacks basic. That only works if every constraint is $\le$ with a non-negative right-hand side, because then the origin is feasible.

Problems with $\ge$ or $=$ constraints need a different start. One special case is easy. Multiply each $\ge$ row by $-1$ to turn it into a $\le$ row; its slack then starts with a negative value. If that starting tableau already passes the optimality test, the dual simplex method of Chapter 6 handles the negative values. In general, you'd need the big-M or two-phase method, which the course mentions only by name.

> [!question]- Check yourself: a maximisation tableau has all $z_j - c_j \ge 0$, every basic variable is positive, and the nonbasic $x_4$ has $z_j - c_j = 0$. What do you conclude?
> The current corner is optimal, but it isn't the only optimum. If $x_4$'s column has a positive entry, pivoting $x_4$ in moves to another corner with the same $z$, and every point on the edge between them is optimal too. (If the column has no positive entry, the other optima run off along an unbounded edge instead.)

**How the MAP asks this:** the 2025 MAP 1 re-do offered "the problem is unbounded" as an answer option for a two-variable LP [EXAMS p292], and older papers ask "can you find an alternative optimal solution?" in branch-and-bound questions [EXAMS p3], [EXAMS p34]. Both come back in [[l10-branch-and-bound|Chapter 10]].

*Sources: [LPR p69–71, p113–115], [W12 p67], [W910 p17]*

## 5. Minimisation tableaus

Everything so far maximised. To minimise, there are two options. The one minimisation tableau in the past papers uses the second.

**Option 1: turn it into a maximisation.** Minimising $z$ gives the same solution as maximising $-z$. So multiply the objective by $-1$, run the method exactly as in section 2, and flip the sign of the final value.

**Option 2: work on the minimisation directly, with the signs reversed.** Recall that the reduced cost $z_j - c_j$ is how much $z$ drops when you bring in one unit of $x_j$ (section 1). When you maximise, you want $z$ to grow, so a variable is worth entering when $z_j - c_j < 0$. When you minimise, you want $z$ to *drop*, so a variable is worth entering when $z_j - c_j > 0$. So for a minimisation:

- the tableau is optimal when every $z_j - c_j \le 0$;
- otherwise the entering variable has the most positive $z_j - c_j$ (Claude: the mirror image of Dantzig's rule);
- the ratio test and pivoting are unchanged.

Here's that real exam tableau. The 2012 first partial exam gave this integer program and the optimal tableau of its LP relaxation (the same problem without the requirement that $x_1$ and $x_2$ be integers), and asked for a Gomory cut (Chapter 11):

$$\min\ z = -x_2 \quad \text{subject to } 3x_1 + 2x_2 \le 6,\quad -3x_1 + 2x_2 \le 0,\quad x_1, x_2 \ge 0.$$

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| | $c_j$ | 0 | −1 | 0 | 0 | |
| 0 | $x_1$ | 1 | 0 | 1/6 | −1/6 | 1 |
| −1 | $x_2$ | 0 | 1 | 1/4 | 1/4 | 3/2 |
| | $z_j$ | 0 | −1 | −1/4 | −1/4 | |
| | $\bar c_j$ | 0 | 0 | −1/4 | −1/4 | −3/2 |

Two things to notice. First, the bottom row is labelled $\bar c_j$ ("c-bar"). That's just another name the course uses for $z_j - c_j$. Second, its entries are $\le 0$. For a minimisation that means *optimal*, not "keep going". The solution is $x_1 = 1$, $x_2 = \tfrac32$, with $z = -\tfrac32$. Check: $\sum c_B \hat b_i = 0 \times 1 + (-1) \times \tfrac32 = -\tfrac32$. ✓

> [!warning] Check the objective sense first
> Before you judge a tableau, look at whether the problem says max or min. The same bottom row means "optimal" for one and "not optimal" for the other.

> [!question]- Check yourself: in a minimisation tableau, the bottom row is $(0, 0, 2, -1)$. Is it optimal? If not, who enters?
> Not optimal: the entry 2 is positive, and a minimisation is optimal only when every entry is $\le 0$. The variable with the most positive entry enters, so $x_3$.

**How the MAP asks this:** in the 2012–2015 papers, the tableau you're given for a Gomory-cut question is sometimes a minimisation, like the one above.

*Sources: [LPR p12, p67, p113–115], [EXAMS p5]*

## 6. Exam-style practice: reading a tableau

The MAPs are mostly multiple choice, with points deducted for wrong answers. These two questions practise the kind of tableau reading they test. They use exercise R1(d) from the exercise sheet:

$$\max\ z = 2x_1 + x_2 \quad \text{subject to } x_1 + 4x_2 \le 6,\quad 3x_1 + 4x_2 \le 10,\quad x_1, x_2 \ge 0,$$

with slacks $x_3$ and $x_4$.

> [!question] Question 1
> In the starting tableau (all slacks basic), which variable enters and which leaves?
> (a) $x_1$ enters, $x_3$ leaves. (b) $x_1$ enters, $x_4$ leaves. (c) $x_2$ enters, $x_3$ leaves. (d) $x_2$ enters, $x_4$ leaves.

> [!success]- Answer to question 1
> **(b).** The starting reduced costs are $-2$ for $x_1$ and $-1$ for $x_2$, so $x_1$ enters (most negative). The ratios are $6/1 = 6$ for the $x_3$ row and $10/3 \approx 3.33$ for the $x_4$ row, so $x_4$ leaves.

After that one pivot, the tableau is:

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| 0 | $x_3$ | 0 | 8/3 | 1 | −1/3 | 8/3 |
| 2 | $x_1$ | 1 | 4/3 | 0 | 1/3 | 10/3 |
| | $z_j - c_j$ | 0 | 5/3 | 0 | 2/3 | 20/3 |

> [!question] Question 2
> Which statements about this tableau are correct? (More than one may be.)
> (a) It's optimal, with $x_1 = \tfrac{10}{3}$ and $x_2 = 0$. (b) The first constraint, $x_1 + 4x_2 \le 6$, is binding. (c) One extra unit on the right-hand side of the second constraint would raise $z$ by $\tfrac23$. (d) The problem has multiple optima.

> [!success]- Answer to question 2
> **(a) and (c).**
> (a) Correct: every reduced cost is $\ge 0$, so it's optimal; $x_1 = \tfrac{10}{3}$ is read from $\hat b_i$, and $x_2$ is nonbasic, so 0.
> (b) Wrong: the first constraint's slack $x_3 = \tfrac83 > 0$, so it isn't binding.
> (c) Correct: the reduced cost under $x_4$, the second constraint's slack, is $\tfrac23$. That's its shadow price.
> (d) Wrong: both nonbasic variables have strictly positive reduced costs ($\tfrac53$ and $\tfrac23$), so the optimum is unique.
>
> The official handwritten solution reaches the same answer graphically: $x_1 = \tfrac{10}{3}$, $x_2 = 0$, $z = \tfrac{20}{3}$, with the first constraint not binding and dual values (another name for shadow prices; Chapter 5) of 0 and $\tfrac23$.

*Sources: [EXR p1], [LPSOL p10–12]*

## Putting it together

This is Exercise 6 from the Weeks 1–2 exercise set. It runs through everything in this chapter, and it springs two surprises at the end. Try it on paper before opening the solution.

Maximise $z = x_1 + x_2 + x_3$ subject to

$$
x_1 + x_2 + x_3 \le 4, \qquad x_1 \le 2, \qquad x_3 \le 3, \qquad 3x_2 + x_3 \le 6, \qquad x_1, x_2, x_3 \ge 0,
$$

using $x_4, x_5, x_6, x_7$ as the slack variables.

> [!note]- Claude-written solution (verified 2026-11-29 with an exact-fraction script)
> **Start (corner at the origin).**
>
> | $c_B$ | Basis | $x_1$ ↓ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $x_7$ | $\hat b_i$ | Ratio |
> |---|---|---|---|---|---|---|---|---|---|---|
> | | $c_j$ | 1 | 1 | 1 | 0 | 0 | 0 | 0 | | |
> | 0 | $x_4$ | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 4 | 4 |
> | 0 | $x_5$ ← | **(1)** | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 2 |
> | 0 | $x_6$ | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 3 | — |
> | 0 | $x_7$ | 0 | 3 | 1 | 0 | 0 | 0 | 1 | 6 | — |
> | | $z_j - c_j$ | −1 | −1 | −1 | 0 | 0 | 0 | 0 | 0 | |
>
> Three variables tie at $-1$. Using the lowest-index convention, $x_1$ enters. The ratios are 4 and 2, so $x_5$ leaves.
>
> **Iteration 1.** The new $x_1$ row is the old $x_5$ row. The $x_4$ row becomes $(1,1,1,1,0,0,0 \mid 4) - (1,0,0,0,1,0,0 \mid 2) = (0,1,1,1,-1,0,0 \mid 2)$. The reduced-cost row becomes $(0,-1,-1,0,1,0,0 \mid 2)$.
>
> | $c_B$ | Basis | $x_1$ | $x_2$ ↓ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $x_7$ | $\hat b_i$ | Ratio |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 0 | $x_4$ ← | 0 | **(1)** | 1 | 1 | −1 | 0 | 0 | 2 | 2 |
> | 1 | $x_1$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 2 | — |
> | 0 | $x_6$ | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 3 | — |
> | 0 | $x_7$ | 0 | 3 | 1 | 0 | 0 | 0 | 1 | 6 | 2 |
> | | $z_j - c_j$ | 0 | −1 | −1 | 0 | 1 | 0 | 0 | 2 | |
>
> $x_2$ enters (lowest index among the tied $-1$s). **Surprise 1:** the ratio test ties, since both $x_4$ and $x_7$ give 2. That means both basic variables hit zero at the same moment as $x_2$ grows. Only one can leave; here $x_4$ (the first row) does. The other, $x_7$, stays in the basis with value 0.
>
> **Iteration 2.** The new $x_2$ row is the old $x_4$ row. The $x_7$ row becomes $(0,3,1,0,0,0,1 \mid 6) - 3 \times (0,1,1,1,-1,0,0 \mid 2) = (0,0,-2,-3,3,0,1 \mid 0)$. The reduced-cost row becomes $(0,-1,-1,0,1,0,0 \mid 2) + (0,1,1,1,-1,0,0 \mid 2) = (0,0,0,1,0,0,0 \mid 4)$.
>
> | $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $x_7$ | $\hat b_i$ |
> |---|---|---|---|---|---|---|---|---|---|
> | 1 | $x_2$ | 0 | 1 | 1 | 1 | −1 | 0 | 0 | 2 |
> | 1 | $x_1$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 2 |
> | 0 | $x_6$ | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 3 |
> | 0 | $x_7$ | 0 | 0 | −2 | −3 | 3 | 0 | 1 | 0 |
> | | $z_j - c_j$ | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 4 |
>
> **Optimal:** every reduced cost is $\ge 0$. The solution is $x_1 = 2$, $x_2 = 2$, $x_3 = 0$, with $z = 4$.
>
> **Reading it.** The basic variable $x_7$ equals 0, so the corner is degenerate: the point (2, 2, 0) also lies on the plane $3x_2 + x_3 = 6$.
>
> **Surprise 2:** two nonbasic variables, $x_3$ and $x_5$, have reduced cost 0. Bringing in $x_3$ (ratio test: $x_2$ leaves at ratio 2) moves to the point (2, 0, 2), also with $z = 4$. So there are multiple optima.
>
> Bringing in $x_5$ is different: because the corner is degenerate, its ratio test gives 0 (the $x_7$ row, $0/3$), so the pivot changes the basis but not the point. This is why the multiple-optima rule needs a non-degenerate corner. Points like (1, 1, 2) are optimal too: the objective $x_1 + x_2 + x_3$ is parallel to the first constraint, so a whole face of the region is optimal.

The exercise set follows this with three more questions on the same LP: find its dual solution (Exercise 8), add the constraint $x_1 + x_2 \le 2$ (Exercise 9), and re-optimise with the dual simplex method (Exercise 10). Those belong to Chapters 5 and 6.

*Sources: [W12 p99–102], [LPR p70]*

## Key takeaways

- A tableau is the simplex method in a grid: a $c_j$ row, one row per constraint, the Basis and $c_B$ columns, and the $z_j$ and $z_j - c_j$ rows. The bottom-right cell is the current $z$.
- One iteration: the most negative $z_j - c_j$ enters; the smallest ratio $\hat b_i / (\text{positive entry})$ leaves; then pivot so the entering column becomes a unit column. Check $\sum c_B \hat b_i = z$ after each pivot.
- A maximisation tableau is optimal when every $z_j - c_j \ge 0$; a minimisation tableau is optimal when every $z_j - c_j \le 0$. The course sometimes writes $\bar c_j$ for $z_j - c_j$.
- Special cases: a zero reduced cost on a nonbasic variable (at a non-degenerate corner) means multiple optima; a negative reduced cost with no positive entry in its column means unbounded; a basic variable at zero means degenerate.
- In the final tableau, slack values show unused resources. A slack of 0 means a binding constraint, and the reduced cost under that slack column is the resource's shadow price.

## Words to know

| Term | Meaning |
|---|---|
| tableau | The grid of numbers the simplex method works in |
| $c_j$ row | Each variable's objective coefficient |
| constraint row | One slack-form equation; its $\hat b_i$ is the current value of the row's basic variable |
| Basis column | Which variable is basic in each row |
| $c_B$ column | The objective coefficient of each row's basic variable |
| $z_j$ row | $\sum c_B \times$ (entries of column $j$) |
| $z_j - c_j$ row | The reduced costs (also written $\bar c_j$); the bottom-right cell is the current $z$ |
| reduced cost | $z_j - c_j$: how much $z$ drops when one unit of $x_j$ is brought into the solution (negative means $z$ rises) |
| pivot element | The entry where the entering column meets the leaving row |
| binding constraint | A constraint that holds with equality at the solution (its slack is zero) |
| scarce resource | A resource whose constraint is binding |
| abundant resource | A resource with leftover capacity (positive slack); its shadow price is 0 |
| shadow price | How much the optimal objective rises per extra unit of a constraint's right-hand side; in the final tableau, the reduced cost under that constraint's slack |
| unique | Only one optimal solution: every nonbasic reduced cost is strictly positive (maximisation) |
| multiple optima | More than one optimal solution: at a non-degenerate optimum, some nonbasic variable has reduced cost 0 |
| unbounded | The objective can grow without limit: a negative reduced cost with no positive entry in its column |

## What to skip

- **The general tableau in symbols:** the slides' version with $\hat a_{ij}$, index sets and the position notation $(i)$. Know how to use a tableau, not how to write it abstractly.
- **The pseudocode:** the primal simplex algorithm written with set notation. Know the three rules, not the notation.

## Practice

- **Warm-up:** the check questions in sections 2 and 5.
- **Multiple choice:** the two questions in section 6.
- **Full run:** Exercise 6 in [[l04-simplex-tableau#Putting it together]].
- **Past MAP, direct question.** In the [[map1-redo-2025-11-05#Q4|November 2025 MAP 1 re-do]], question 4 (2 points), you're given a linear program in standard maximisation form and asked whether the simplex method can start (a) immediately, (b) after adding a non-negative variable to each constraint, (c) after subtracting a non-negative variable from each constraint, or (d) none of these [EXAMS p291].

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p289, p291]*
>
> **Answer: (b).** It's the letter in the answer table on the paper's cover. *Why it's (b) (Claude):* the usual textbook meaning of "standard maximisation form" is a maximisation with $\le$ constraints and non-negative variables; the course textbook, Hillier & Lieberman, uses it that way (Claude). For that form, you add a non-negative slack variable to each constraint, and if every right-hand side is non-negative, the slacks give the starting basis ([[l03-simplex-method#3. From inequalities to equations: slack variables|Chapter 3, section 3]]).
>
> *Why not the others (Claude):* (a) is wrong, because the tableau needs equations with a ready-made basis. (c) describes surplus variables, which belong to $\ge$ constraints, and they'd make the starting solution infeasible. (d) is wrong if (b) works.
>
> A caveat: the LP review slides use "standard form" for the version that already has equations [LPR p8–9]. Under that reading there's no ready-made basis in general. Then the added variables would be *artificial* variables, which need the big-M or two-phase method that the course doesn't teach. So the question's wording is ambiguous, but the official key confirms the textbook reading.

- **Past papers, building on a tableau.** The 1st partial exams of 2012 and 2013 and the 1st re-do of January 2015 give an optimal tableau and ask for a Gomory cut, then re-optimisation with the dual simplex method [EXAMS p5], [EXAMS p36], [EXAMS p76]. So does the January 2014 re-do of the 1st partial [EXAMS p51]. These come back in Chapters 6 and 11. The 2013 final asks for the bi-objective simplex method [EXAMS p27], which comes back in [[l15-multi-objective-optimisation#Putting it together|Chapter 15]].

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. How to read a tableau | LPR p54, p59, p67 |
| 2. The rules and a full run | LPR p59–61, p63–68, p71 · W12 p65–68 |
| 3. Reading the final tableau | LPR p61, p82, p99–100 · W34 p22–24, p27 |
| 4. Special cases | LPR p69–71, p113–115 · W12 p67 · W910 p17 |
| 5. Minimisation tableaus | LPR p12, p67, p113–115 |
| 6. Exam-style practice | EXR p1 · LPSOL p10–12 |
| Putting it together | W12 p99–102 · LPR p70 |
