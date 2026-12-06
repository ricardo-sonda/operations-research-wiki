---
title: "Chapter 11 · Cutting planes, branch-and-cut and preprocessing"
type: lecture
chapter: 11
sources: [W78, EXR, EXAMS]
map: 1
tier: must
hours: 2.5
topics: []
tags: [lecture, integer-programming]
updated: 2026-12-05
---

> [!abstract] In this chapter
> Branch-and-bound splits the problem. This chapter shrinks it instead: you add **cuts**, extra inequalities that keep every integer point but slice off the fractional LP optimum. You'll learn to test and build cuts by hand, to generate one from a simplex tableau, and to use logic to simplify 0-1 models. MAP 1. Time: about 2.5 hours.

## Before you start

- **The LP relaxation and its bound.** [[l10-branch-and-bound#1. The LP relaxation: an optimistic bound|Chapter 10, section 1]]. This chapter uses the same example.
- **Reading a tableau.** [[l04-simplex-tableau#3. Reading the final tableau|Chapter 4, section 3]]: basic and nonbasic variables, the $\hat b_i$ column.
- **The dual simplex.** [[l06-dual-simplex-and-reoptimisation#3. The dual simplex method, step by step|Chapter 6, section 3]], and its [[l06-dual-simplex-and-reoptimisation#6. Re-optimising after a Gomory cut|section 6]], which re-optimises after a cut.

## What you'll be able to do

- Decide whether an inequality is valid for an integer program, and whether it's a cut.
- Write down the constraints of the convex hull of a small two-variable integer program.
- Apply the Chvátal–Gomory procedure with given multipliers, or find multipliers that give a valid inequality.
- Generate a Gomory cut from a row of an optimal tableau, translate it into $x_1, x_2$, and re-optimise.
- Use logical implications to fix 0-1 variables and add valid inequalities (preprocessing).

## 1. Valid inequalities, cuts and the convex hull

Here is the course's example again. Maximise $z = 2x_1 + x_2$ subject to $3x_1 - 5x_2 \le 0$ and $3x_1 + 5x_2 \le 15$, with $x_1, x_2 \ge 0$ and integer. Its LP relaxation has the optimum $(2.5, 1.5)$ with $z = 6.5$, but the integer optimum is $(1, 2)$ with $z = 4$. Chapter 10 closed this gap by branching. There's another way: add constraints that the integer points don't mind but the fractional optimum does.

![[l11-hull-and-cut.svg]]
*The course's example. Orange: the LP relaxation's region. Black dots: the six integer points. Blue: their convex hull. Green dashed: the cut $3x_1 - 4x_2 \le 1$, which keeps every dot and slices off the LP optimum (red circle). Redrawn from the Weeks 7–8 slides.*

Write $X_I$ for the set of integer points (the six dots). An inequality is a **valid inequality** for $X_I$ if every point of $X_I$ satisfies it. Validity says nothing about the fractional points: a valid inequality may chop off part of the orange triangle, as long as no dot is lost.

A **cut** is a valid inequality that the current LP optimum *violates*. So it separates the LP optimum from the integer points. Add a cut to the LP relaxation and its optimum must move. Add a valid inequality that isn't a cut and nothing changes, because the old optimum still satisfies everything.

Now imagine stretching a rubber band around the six dots. The shape it encloses is the **convex hull** of $X_I$, written $\text{conv}(X_I)$: the smallest convex region that contains all the integer points. Here its corners are $(0,0)$, $(1,1)$, $(1,2)$ and $(0,3)$, and its constraints are

$$
x_1 + x_2 \le 3, \qquad x_1 - x_2 \le 0, \qquad x_1 \le 1 \quad (\text{plus } x_1, x_2 \ge 0).
$$

Every corner of the hull is an integer point. So if you solved the LP over the hull instead of the orange triangle, its optimum would land on a corner and be integer: here $(1, 2)$. That's the ideal the cutting-plane idea aims at (Claude).

### The method: is it valid, is it a cut?

1. **List the integer points.** Go column by column: for $x_1 = 0, 1, 2, \dots$, find which whole values of $x_2$ satisfy every constraint.
2. **Check validity.** Plug every point into the inequality. If one point breaks it, it's not valid.
3. **Check the cut property.** Plug the LP optimum in. If the LP optimum breaks it (and it's valid), it's a cut.

By the course's definition a cut is always valid, so "a cut that isn't valid" can't happen. The MAP options include that combination anyway, as a trap.

### Worked example: the November 2022 MAP 2 re-do, question I.1

Maximise $x_1 + 4x_2$ subject to $2x_1 + 3x_2 \le 11$ and $x_1 + x_2 \le 5$, $x_1, x_2$ non-negative integers. The LP optimum is $(0, \tfrac{11}{3})$ with $z = \tfrac{44}{3}$. Part (b) asks about $-3x_1 + x_2 \le 3$; part (c) asks for the convex hull [EXAMS p231–232].

**Step 1, the integer points.** For $x_2 = 3$: $2x_1 \le 2$, so $x_1 \in \{0, 1\}$. For $x_2 = 2$: $2x_1 \le 5$, so $x_1 \le 2$. For $x_2 = 1$: $x_1 \le 4$. For $x_2 = 0$: $x_1 \le 5$. And $x_2 = 4$ is impossible ($3 \cdot 4 > 11$).

**Step 2, valid?** The largest value of $-3x_1 + x_2$ over these points is at $(0, 3)$: $0 + 3 = 3 \le 3$. Any point with $x_1 \ge 1$ gives at most $-3 + 3 = 0$. So it's valid.

**Step 3, a cut?** At $(0, \tfrac{11}{3})$: $\tfrac{11}{3} > 3$. Violated, so it's a cut. **Answer: (a)**, valid and a cut.

**The hull.** The outermost points are $(0,0)$, $(5,0)$, $(4,1)$, $(1,3)$, $(0,3)$. Walk around them: $(5,0)$ to $(4,1)$ lies on $x_1 + x_2 = 5$; $(4,1)$ to $(1,3)$ lies on $2x_1 + 3x_2 = 11$ (check: $8 + 3 = 11$ and $2 + 9 = 11$); $(1,3)$ to $(0,3)$ is $x_2 = 3$. So the hull is the original two constraints plus $x_2 \le 3$: **answer (b)**. Option (d) adds $x_1 + 2x_2 \le 6$, which $(1,3)$ breaks ($1 + 6 = 7$), so that one isn't even valid.

**What just happened.** Validity is checked on the dots, the cut property on the LP optimum. The common slip is checking validity on the LP region's corners instead: a valid inequality may cut fractional corners off. That's the whole point.

> [!question]- Check yourself: the October 2022 MAP 2, question I.1
> Maximise $4x_1 + x_2$ subject to $3x_1 + 2x_2 \le 5$, $x_1 + x_2 \le 2$, non-negative integers. The LP optimum is $(\tfrac53, 0)$. (b) Is $-2x_1 + x_2 \le 2$ valid, a cut, both or neither? (c) What does the convex hull add to $x_1, x_2 \ge 0$?
>
> *Official answers:* (b) valid but not a cut; (c) $x_1 + x_2 \le 2$ and $x_1 \le 1$ [EXAMS p219–220]. *Why (Claude):* the integer points are $(0,0), (1,0), (0,1), (1,1), (0,2)$. The largest $-2x_1 + x_2$ among them is 2, at $(0,2)$, so it's valid. At the LP optimum it's $-\tfrac{10}{3} \le 2$, so it isn't a cut. The hull's corners are $(0,0), (1,0), (1,1), (0,2)$, which gives $x_1 \le 1$ and $x_1 + x_2 \le 2$.

**How the MAP asks this:** "valid and/or a cut?" in three MAP papers and "the constraints of the convex hull are…" in four, since 2022, about 2 points each. See [[l11-cutting-planes-and-preprocessing#Practice]].

*Sources: [W78 p36–39], [EXAMS p219–220, p231–232]*

## 2. The Chvátal–Gomory procedure: combine, then round

Checking an inequality someone hands you is easy. But where do good valid inequalities come from? The **Chvátal–Gomory procedure** builds them from the constraints you already have, in three steps: combine, round the left-hand side down, round the right-hand side down.

The procedure uses **multipliers**: one non-negative number per $\le$ constraint, written $y_1, y_2, \dots$. You multiply each constraint by its multiplier and add the results. The multipliers must be non-negative so that the $\le$ signs survive the multiplication.

### The three steps, and why each is safe

1. **Combine.** Multiply constraint $i$ by $y_i \ge 0$ and add. Every point of the LP region satisfies the sum, because it satisfies each part.
2. **Round the left-hand coefficients down.** Replace each coefficient $a$ by its floor $\lfloor a \rfloor$, the largest whole number not above it (so $\lfloor 2.5 \rfloor = 2$ and $\lfloor -0.1 \rfloor = -1$). Because $x \ge 0$, a smaller coefficient can only make the left side smaller, so the inequality still holds for every point of the LP region.
3. **Round the right-hand side down.** Now the left side has whole coefficients, so at an integer point it's a whole number. And a whole number that is at most 6.5, say, is at most 6. This step can cut fractional points off, so the result is valid for the integer points only.

### Worked example: the course's example

Take multipliers $y = (\tfrac{7}{30}, \tfrac{13}{30})$ for $3x_1 - 5x_2 \le 0$ and $3x_1 + 5x_2 \le 15$.

- **Combine.** Coefficient of $x_1$: $\tfrac{7}{30} \cdot 3 + \tfrac{13}{30} \cdot 3 = \tfrac{60}{30} = 2$. Coefficient of $x_2$: $\tfrac{7}{30} \cdot (-5) + \tfrac{13}{30} \cdot 5 = \tfrac{30}{30} = 1$. Right side: $\tfrac{7}{30} \cdot 0 + \tfrac{13}{30} \cdot 15 = \tfrac{195}{30} = 6.5$. So $2x_1 + x_2 \le 6.5$.
- **Round the left side.** The coefficients 2 and 1 are already whole, so nothing changes.
- **Round the right side.** $\lfloor 6.5 \rfloor = 6$, giving $2x_1 + x_2 \le 6$.

The LP optimum $(2.5, 1.5)$ has $2x_1 + x_2 = 6.5 > 6$, so this valid inequality is also a cut.

> [!tip] Claude's take: these multipliers are the shadow prices
> $\tfrac{7}{30}$ and $\tfrac{13}{30}$ are the dual values of the two constraints (the reduced costs under the slacks in section 3's tableau; see [[l05-duality|Chapter 5]]). Combining with them rebuilds the objective $2x_1 + x_2$ with right side equal to the LP optimum 6.5. Rounding then says "an integer point can't score more than 6". Any other non-negative multipliers work too; they just give other inequalities.

Two practical notes. A $\ge$ constraint must first be multiplied by $-1$ to make it $\le$. And the course states that every valid inequality for the integer points can be reached by repeating the procedure a finite number of times, so in principle it's all you need.

**What just happened.** Combining is pure LP logic; only step 3 uses integrality. The common confusion: a Chvátal–Gomory inequality is always *valid*, but it's a *cut* only if the LP optimum breaks it. The November 2024 MAP 2 re-do tests exactly this: the procedure generates valid inequalities, not necessarily cuts [EXAMS p274].

> [!question]- Check yourself: the October 2022 MAP 2, question I.1(d)
> Combine $-2x_1 + x_2 \le 2$ and $3x_1 + 2x_2 \le 5$ with multipliers 1 and $\tfrac23$. What does the procedure give: (a) $2x_2 \le 5$, (b) $\tfrac73 x_2 \le \tfrac{16}{3}$, (c) $x_2 \le 2$, (d) $x_1 + 3x_2 \le 7$?
>
> **Answer: (a)**, with (c) also accepted (official) [EXAMS p220]. *Why (Claude):* combining gives $(-2 + 2)x_1 + (1 + \tfrac43)x_2 \le 2 + \tfrac{10}{3}$, that is $\tfrac73 x_2 \le \tfrac{16}{3}$, which is option (b), stopped after step 1. Rounding $\tfrac73$ down to 2 gives $2x_2 \le \tfrac{16}{3}$, and rounding the right side gives $2x_2 \le 5$. Option (c) follows by one more round (multiplier $\tfrac12$): $x_2 \le 2.5$, so $x_2 \le 2$.

**How the MAP asks this:** "present a valid inequality and justify" (2.5 points in the November 2025 MAP 1 re-do), "which inequality does the procedure give with these multipliers?", or "what is the method used for?". See [[l11-cutting-planes-and-preprocessing#Practice]].

*Sources: [W78 p40–43], [EXAMS p220, p274]*

## 3. Gomory cuts: a cut from one tableau row

The procedure in section 2 needs multipliers, and someone has to choose them. A **Gomory cut** chooses for you: it applies the same rounding to one row of the optimal simplex tableau, which is already a valid equation.

### The idea in plain words

Recall the **fractional part** from [[l06-dual-simplex-and-reoptimisation#6. Re-optimising after a Gomory cut|Chapter 6]]: a number minus its floor, so it's always between 0 and 1. For example, $2.5 \to 0.5$, $\tfrac16 \to \tfrac16$, and $-\tfrac{1}{10} \to -\tfrac{1}{10} - (-1) = \tfrac{9}{10}$. Write $f(a)$ for the fractional part of $a$.

Write $\hat a_{ij}$ for the entry of row $i$ under the nonbasic variable $x_j$. Then row $i$ says: basic variable $+ \sum_j \hat a_{ij} x_j = \hat b_i$. All variables are non-negative, so rounding the entries down keeps the left side at most $\hat b_i$, and an integer left side is then at most $\lfloor \hat b_i \rfloor$. Subtracting this rounded version from the exact row leaves only fractional parts:

$$
\sum_{j \text{ nonbasic}} f(\hat a_{ij})\, x_j \;\ge\; f(\hat b_i).
$$

In words: the fractional parts of the row's nonbasic entries, times their variables, must add up to at least the fractional part of the row's value. At the LP optimum every nonbasic variable is 0, so the left side is $0 < f(\hat b_i)$. The LP optimum always breaks the cut.

One condition hides in this: the slack variables must be integers too. That holds when all constraint coefficients and right-hand sides are integers (Claude).

### The method

1. Pick a row whose $\hat b_i$ is fractional.
2. Write $f$ of each nonbasic entry in that row, and $f(\hat b_i)$. Integer entries give 0 and drop out.
3. Write the cut $\sum f(\hat a_{ij}) x_j \ge f(\hat b_i)$.
4. To see it in the $x_1 x_2$ picture, replace each slack by its definition from the original constraints, and simplify.

### Worked example: the course's tableau

With slacks $x_3 = -3x_1 + 5x_2$ and $x_4 = 15 - 3x_1 - 5x_2$, the optimal tableau of the LP relaxation is:

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|
| | $c_j$ | 2 | 1 | 0 | 0 | |
| 2 | $x_1$ | 1 | 0 | 1/6 | 1/6 | 5/2 |
| 1 | $x_2$ | 0 | 1 | −1/10 | 1/10 | 3/2 |
| | $z_j - c_j$ | 0 | 0 | 7/30 | 13/30 | 13/2 |

(The course writes $\tfrac{5}{30}$, $\tfrac{75}{30}$, $\tfrac{15}{10}$ and $\tfrac{195}{30}$; same numbers.)

**From the $x_1$ row.** $f(\tfrac16) = \tfrac16$ twice, and $f(\tfrac52) = \tfrac12$. The cut is $\tfrac16 x_3 + \tfrac16 x_4 \ge \tfrac12$. Substitute the slacks: $x_3 + x_4 = (-3x_1 + 5x_2) + (15 - 3x_1 - 5x_2) = 15 - 6x_1$. So $\tfrac16(15 - 6x_1) \ge \tfrac12$, which is $2.5 - x_1 \ge 0.5$, or $x_1 \le 2$.

**From the $x_2$ row.** $f(-\tfrac{1}{10}) = \tfrac{9}{10}$, $f(\tfrac{1}{10}) = \tfrac{1}{10}$, $f(\tfrac32) = \tfrac12$. The cut is $\tfrac{9}{10} x_3 + \tfrac{1}{10} x_4 \ge \tfrac12$. Substituting: $\tfrac{9}{10}(-3x_1 + 5x_2) + \tfrac{1}{10}(15 - 3x_1 - 5x_2) = -3x_1 + 4x_2 + 1.5$. So $-3x_1 + 4x_2 + 1.5 \ge 0.5$, which is $3x_1 - 4x_2 \le 1$: the green line in section 1's figure.

**What just happened.** Each fractional row gives its own cut, and each slices off $(2.5, 1.5)$: $x_1 \le 2$ because $2.5 > 2$, and $3x_1 - 4x_2 \le 1$ because $7.5 - 6 = 1.5 > 1$. The classic slip is the negative entry: $f(-\tfrac{1}{10})$ is $\tfrac{9}{10}$, not $\tfrac{1}{10}$.

> [!question]- Check yourself: a cut from the objective row
> The bottom row can be read the same way: $z + \tfrac{7}{30} x_3 + \tfrac{13}{30} x_4 = \tfrac{13}{2}$, and $z$ is an integer at every integer point. Which cut does it give in $x_1, x_2$?
>
> *Answer (the course gives the result):* $\tfrac{7}{30} x_3 + \tfrac{13}{30} x_4 \ge \tfrac12$. Multiply by 30 and substitute: $7(-3x_1 + 5x_2) + 13(15 - 3x_1 - 5x_2) = 195 - 60x_1 - 30x_2 \ge 15$, so $2x_1 + x_2 \le 6$. It's the same inequality as section 2's Chvátal–Gomory example.

**How the MAP asks this:** not since 2022. In the 2012–2020 papers this was the first half of a 4–7 point question (section 5).

*Sources: [W78 p44–47]*

## 4. The cutting-plane algorithm

One cut moves the LP optimum but rarely makes it integer. So you repeat: add a cut, re-optimise, look at the new optimum, cut again. Re-optimising after a cut is exactly [[l06-dual-simplex-and-reoptimisation#6. Re-optimising after a Gomory cut|Chapter 6, section 6]]: the cut becomes a new row with a negative right-hand side, and the dual simplex repairs it.

### The loop

1. Solve the LP relaxation.
2. If the optimum is integer, stop: it's the integer optimum.
3. Otherwise pick a fractional row and generate its Gomory cut.
4. Multiply the cut by $-1$, add a new slack, and append it as a row.
5. Re-optimise with the dual simplex, then go back to step 2.

### Worked example: three cuts on the course's example

**Cut 1, $x_1 \le 2$.** As in Chapter 6, multiply the cut $\tfrac16 x_3 + \tfrac16 x_4 \ge \tfrac12$ by $-1$ and add a slack $x_5$: $-\tfrac16 x_3 - \tfrac16 x_4 + x_5 = -\tfrac12$. (In $x$-terms, $x_5$ is the slack of $x_1 + x_5 = 2$.) The leaving variable is $x_5$. The ratios are $\tfrac{7}{30} \div \tfrac16 = \tfrac75$ and $\tfrac{13}{30} \div \tfrac16 = \tfrac{13}{5}$, so $x_3$ enters. One pivot gives:

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| 2 | $x_1$ | 1 | 0 | 0 | 0 | 1 | 2 |
| 1 | $x_2$ | 0 | 1 | 0 | 1/5 | −3/5 | 9/5 |
| 0 | $x_3$ | 0 | 0 | 1 | 1 | −6 | 3 |
| | $z_j - c_j$ | 0 | 0 | 0 | 1/5 | 7/5 | 29/5 |

**Cut 2, from the $x_2$ row.** $f(\tfrac15) = \tfrac15$, $f(-\tfrac35) = \tfrac25$, $f(\tfrac95) = \tfrac45$: the cut is $\tfrac15 x_4 + \tfrac25 x_5 \ge \tfrac45$. With $x_4 = 15 - 3x_1 - 5x_2$ and $x_5 = 2 - x_1$, the left side is $3.8 - x_1 - x_2$, so the cut is $x_1 + x_2 \le 3$. Its slack is $x_6$.

**Cut 3.** After cut 2, the dual simplex needs two pivots ($x_4$ enters, then $x_5$), ending at $(\tfrac{15}{8}, \tfrac98)$ with $z = \tfrac{39}{8}$ (Claude computed these). The $x_1$ row there gives the cut $\tfrac18 x_3 + \tfrac58 x_6 \ge \tfrac78$, which simplifies to $x_1 \le 1$, the third cut in the course's figures. One more pivot reaches $(1, 2)$ with $z = 4$: integer, so the algorithm stops.

| Step | Cut added | LP optimum | $z$ |
|---|---|---|---|
| 0 | none | (5/2, 3/2) | 13/2 |
| 1 | $x_1 \le 2$ | (2, 9/5) | 29/5 |
| 2 | $x_1 + x_2 \le 3$ | (15/8, 9/8) | 39/8 |
| 3 | $x_1 \le 1$ | (1, 2) | 4 |

![[l11-cutting-plane-run.svg]]
*The three cuts and the LP optimum after each (points 0 to 3). Point 3 is the integer optimum. Redrawn from the Weeks 7–8 slides.*

**What just happened.** Each cut lowered the bound ($6.5 \to 5.8 \to 4.875 \to 4$) until the LP optimum was an integer point. The course stresses the catch: the algorithm terminates after finitely many cuts, but in practice it can be very slow, which is why stronger cuts and the combination with branching (section 6) matter.

> [!question]- Check yourself
> After cut 1, why doesn't the integer point $(2, 1)$ show up as the new optimum? It satisfies $x_1 \le 2$.
>
> *Answer (Claude):* it isn't feasible at all: $3 \cdot 2 - 5 \cdot 1 = 1 > 0$ breaks the first constraint. No integer point has $x_1 = 2$, which is why cut 3, $x_1 \le 1$, is valid.

**How the MAP asks this:** not as a full run. MAP 1 asks for the LP optimum from a figure and then for one cut (see [[l11-cutting-planes-and-preprocessing#Putting it together]]).

*Sources: [W78 p49–57]*

## 5. The old exam question: cut, draw, re-optimise

From 2012 to 2020 the first-partial papers ended with one recurring question: an integer program, the optimal tableau of its relaxation, "generate a Gomory cut from row so-and-so, show it in the $x_1x_2$ plane, and re-optimise with the dual simplex". Chapter 6 worked through the re-optimising half of the 2012–2015 papers. Here is the most repeated instance in full.

### Worked example: the October 2017 first partial, question III (7 points)

Maximise $2x_1 + 3x_2$ subject to $2x_1 + 2x_2 \le 7$, $x_1 \le 2$, $x_2 \le 2$, with $x_1, x_2 \ge 0$ and integer. The slacks are $s_1, s_2, s_3$. Cut from the $x_1$ row, show the cut in the $x_1x_2$ plane, and re-optimise, naming only the leaving and entering variables [EXAMS p141].

| $c_B$ | Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|
| | $c_j$ | 2 | 3 | 0 | 0 | 0 | |
| 2 | $x_1$ | 1 | 0 | 1/2 | 0 | −1 | 3/2 |
| 0 | $s_2$ | 0 | 0 | −1/2 | 1 | 1 | 1/2 |
| 3 | $x_2$ | 0 | 1 | 0 | 0 | 1 | 2 |
| | $z_j - c_j$ | 0 | 0 | 1 | 0 | 1 | 9 |

**The cut.** In the $x_1$ row the nonbasic entries are $\tfrac12$ (under $s_1$) and $-1$ (under $s_3$). Their fractional parts are $\tfrac12$ and 0, and $f(\tfrac32) = \tfrac12$. So the cut is $\tfrac12 s_1 \ge \tfrac12$; $s_3$ drops out because $-1$ is a whole number.

**In the $x_1x_2$ plane.** From the first constraint, $s_1 = 7 - 2x_1 - 2x_2$. So $\tfrac12(7 - 2x_1 - 2x_2) \ge \tfrac12$, which gives $x_1 + x_2 \le 3$. This line runs through $(1, 2)$ and $(2, 1)$ and slices the corner $(\tfrac32, 2)$ off the LP region.

**Re-optimise.** The new row is $-\tfrac12 s_1 + s_4 = -\tfrac12$, so $s_4$ leaves. Its only negative entry is under $s_1$ (ratio $1 \div \tfrac12 = 2$), so $s_1$ enters. After the pivot:

| $c_B$ | Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | $s_4$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|---|
| 2 | $x_1$ | 1 | 0 | 0 | 0 | −1 | 1 | 1 |
| 0 | $s_2$ | 0 | 0 | 0 | 1 | 1 | −1 | 1 |
| 3 | $x_2$ | 0 | 1 | 0 | 0 | 1 | 0 | 2 |
| 0 | $s_1$ | 0 | 0 | 1 | 0 | 0 | −2 | 1 |
| | $z_j - c_j$ | 0 | 0 | 0 | 0 | 1 | 2 | 8 |

All $\hat b_i \ge 0$ and all $z_j - c_j \ge 0$: optimal, at $x = (1, 2)$ with $z = 8$. Both values are whole, so this is also the integer optimum. Check: $2 + 6 = 8$, and $2 + 4 = 6 \le 7$.

The official handwritten answer has the same cut, the same entering and leaving variables and the same solution [EXAMS p141]. Claude: two entries in its final tableau slip. The $x_1$ row's entry under $s_4$ is written $-1$; it must be $+1$, since the $z_j$ row's 2 under $s_4$ equals $2 \cdot 1$. And the $s_1$ row shows a 1 under $s_2$, where a basic column needs 0.

**What just happened.** Cut, translate, one dual-simplex pivot, done. When a whole-number entry makes a variable drop out of the cut, the translation gets shorter, as here.

> [!question]- Check yourself
> In the first tableau, could you cut from the $s_2$ row instead? What would you get?
>
> *Answer (Claude):* yes, $\hat b = \tfrac12$ is fractional. $f(-\tfrac12) = \tfrac12$ and $f(1) = 0$, so the cut is again $\tfrac12 s_1 \ge \tfrac12$, the same $x_1 + x_2 \le 3$.

**How the MAP asks this:** it hasn't since the MAPs began. The same instance came back in the October 2019 partial and the January 2020 re-do [EXAMS p167], [EXAMS p179]; the other papers are in [[l11-cutting-planes-and-preprocessing#Practice]].

*Sources: [EXAMS p141, p167, p179]*

## 6. Branch-and-cut

Cutting planes alone are slow; branch-and-bound alone can build huge trees. **Branch-and-cut** combines them: it's branch-and-bound in which you may also add cuts to the subproblems. The cuts tighten each subproblem's LP bound, so more nodes are pruned by bound and the tree stays smaller. Preprocessing (section 7) can also be repeated at each node.

The course calls this simple idea very effective in practice, and the most useful family of methods for MILP. Commercial solvers such as CPLEX work this way (Claude). You don't have to run it by hand.

> [!question]- Check yourself: the February 2022 exam, question II.4 (1 point)
> In MILP, branch-and-bound and cutting-plane methods can be combined in a method called: (a) branch-and-price, (b) column generation, (c) network branch-and-bound, (d) other (explain)?
>
> **Answer: (d)**, explained as branch-and-cut (official) [EXAMS p207].

**How the MAP asks this:** one-line naming questions like the one above.

*Sources: [W78 p58], [EXAMS p207]*

## 7. Preprocessing 0-1 problems

Before solving a 0-1 model, it often pays to ask simple "what if" questions. If $x_1 = 1$, does some constraint force another variable's value? Each answer is a logical implication, and each implication is a valid inequality. **Preprocessing** means analysing the model this way before solving it: dropping what's redundant, fixing variables, and adding the inequalities you find.

### The method

1. **Fix one variable.** Say $x_1 = 1$, and look at one constraint.
2. **Find the smallest possible left side.** For a $\le$ constraint, give every other variable its cheapest value: 0 if its coefficient is positive, 1 if negative.
3. **Test the others.** If forcing some variable to the "wrong" value pushes even that smallest left side above the right side, it can't take that value. That's an implication.
4. **Write it as a linear inequality.** Use [[l08-modelling-tricks|Chapter 8]]'s rules: "$x_1 = 1 \Rightarrow x_3 = 1$" is $x_1 \le x_3$, "not both" is $x_1 + x_2 \le 1$, and "at least one" is $x_2 + x_3 \ge 1$.

### Worked example: one constraint of the course's preprocessing example

Take $8x_1 + 2x_2 - 4x_3 - 2x_4 \le 3$ with all variables binary. Fix $x_1 = 1$: then $2x_2 - 4x_3 - 2x_4 \le -5$. The smallest left side is $-6$, at $x_2 = 0$, $x_3 = x_4 = 1$.

- If $x_3 = 0$, the smallest left side is $-2$, which is above $-5$. Impossible. So $x_1 = 1 \Rightarrow x_3 = 1$, that is $x_1 \le x_3$.
- If $x_4 = 0$, the smallest is $-4 > -5$. So $x_1 \le x_4$.
- If $x_2 = 1$, the smallest is $2 - 6 = -4 > -5$. So $x_1$ and $x_2$ can't both be 1: $x_1 + x_2 \le 1$.

The course's example does this for all five constraints of a four-variable problem and finds ten such inequalities. Chained together, they fix every variable: $x = (1, 0, 1, 1)$ with $z = -2$, the optimum, found without any simplex step. The LP relaxation, by comparison, only promises 4.724, a weak bound.

### Worked example: the November 2012 first partial, question 3.2 (2 points)

The system is $4x_1 + x_2 - 3x_4 \le 2$, $2x_1 + 3x_2 + 3x_4 \le 7$, $x_1 + 4x_2 + 2x_3 \le 5$ and $3x_1 + x_2 + 5x_3 \le 6$, all binary. What follows from $x_1 = 1$ [EXAMS p7]?

- First constraint: $x_2 - 3x_4 \le -2$. With $x_4 = 0$ this needs $x_2 \le -2$: impossible. So $x_4 = 1$, and $x_1 \le x_4$.
- Second constraint with $x_1 = x_4 = 1$: $3x_2 \le 2$, so $x_2 = 0$. Inequality: $x_1 + x_2 \le 1$.
- Fourth constraint: $x_2 + 5x_3 \le 3$, so $x_3 = 0$. Inequality: $x_1 + x_3 \le 1$.

The official answer derives the same chain, but writes the middle inequality as $x_4 + x_2 \le 1$ [EXAMS p7]. Claude: that one isn't valid, because $(x_1, x_2, x_3, x_4) = (0, 1, 0, 1)$ satisfies all four constraints and breaks it. The conclusion $x_2 = 0$ needs $x_1 = 1$, so the valid form is $x_1 + x_2 \le 1$. The November 2013 paper repeats the question and the slip [EXAMS p38].

**What just happened.** Each implication came from one constraint and a "smallest left side" test. The common confusion is the one in that official answer: an implication that needs $x_1 = 1$ must keep $x_1$ in its inequality.

> [!question]- Check yourself: the January 2018 re-do, question III (5 points)
> The binary knapsack constraint $3x_1 + 3x_2 + 3x_3 \le 5$. Give three relevant valid inequalities and explain.
>
> *Answer:* any two items together weigh $6 > 5$, so no two can both be 1: $x_1 + x_2 \le 1$, $x_1 + x_3 \le 1$, $x_2 + x_3 \le 1$. The handwritten answer on the paper writes the three "not both" statements, but its third inequality reads $x_2 + x_3 \le 2$, which should be $\le 1$ [EXAMS p154]. Claude: dividing by 3 and rounding (Chvátal–Gomory with multiplier $\tfrac13$) gives the single stronger $x_1 + x_2 + x_3 \le 1$.

**How the MAP asks this:** it doesn't. Preprocessing appeared in five papers from 2012 to 2018 and never since, so learn the method, don't drill it.

*Sources: [W78 p43, p59–61], [EXAMS p7, p38, p154]*

## Putting it together

The MAP version of this chapter is one short group. The October 2024 MAP 2 and the October 2025 MAP 1 both used this instance: maximise $2x_1 + 5x_2$ subject to $2x_1 + 3x_2 \le 6$ and $x_1 - x_2 \ge -1$, non-negative integers [EXAMS p267–268], [EXAMS p280]. Between them they ask four things.

![[l11-map-instance.svg]]
*The 2024–2025 MAP instance. Orange: LP region. Blue: convex hull. Green dashed: the cut $x_2 \le 1$. Grey dotted: the valid inequality $x_1 + 4x_2 \le 7$, which touches the LP optimum and so doesn't cut it off.*

**(a) The LP relaxation's solution.** The corners are $(0,0)$ with $z = 0$, $(3,0)$ with $z = 6$, $(0,1)$ with $z = 5$, and the crossing of the two lines. There, $x_2 = x_1 + 1$ and $2x_1 + 3(x_1 + 1) = 6$ give $x_1 = \tfrac35$, $x_2 = \tfrac85$, $z = \tfrac65 + 8 = \tfrac{46}{5}$. The best is $(\tfrac35, \tfrac85)$: the official answer in both papers.

**(b) Present a cut and justify (2.5 points in 2025).** The integer points are $(0,0), (1,0), (2,0), (3,0), (0,1), (1,1)$; none has $x_2 \ge 2$, because $x_2 = 2$ needs $x_1 \ge 1$ and then $2x_1 + 6 > 6$. So $x_2 \le 1$ is valid, and since $\tfrac85 > 1$ it cuts off the LP optimum. That's the official answer, justified by $\tfrac85 > 1$ [EXAMS p280]. Claude: a full answer also says why it's valid. It's even a Chvátal–Gomory inequality: multipliers $\tfrac14, \tfrac14$ on $2x_1 + 3x_2 \le 6$ and $-x_1 + x_2 \le 1$ give $\tfrac14 x_1 + x_2 \le \tfrac74$, which rounds to $x_2 \le 1$.

**(c) Present a valid inequality (1.5 points in 2024).** The official answer adds the two constraints, multipliers 1 and 1: $x_1 + 4x_2 \le 7$ [EXAMS p267]. It's valid, but not a cut: the LP optimum gives $\tfrac35 + \tfrac{32}{5} = 7$.

**(d) The convex hull (2 points in 2024).** The hull's corners are $(0,0)$, $(3,0)$, $(1,1)$, $(0,1)$. The edge from $(3,0)$ to $(1,1)$ is $x_1 + 2x_2 = 3$; the edge from $(1,1)$ to $(0,1)$ is $x_2 = 1$. Official answer: $x_1 + 2x_2 \le 3$ and $x_2 \le 1$ [EXAMS p268]. Its best corner, $(1,1)$ with $z = 7$, is the integer optimum.

> [!question]- Check yourself: the November 2024 MAP 2 re-do, question I.1(b)
> Now maximise $5x_1 + x_2$ subject to $2x_1 + 3x_2 \le 6$ and $x_1 - x_2 \le -1$, non-negative integers. The LP optimum is again $(\tfrac35, \tfrac85)$. Present a cut and justify.
>
> *Official answer:* $x_1 \le \tfrac12$: both integer points $(0,1)$ and $(0,2)$ satisfy it, and the LP optimum doesn't, since $\tfrac35 > \tfrac12$ [EXAMS p273]. Claude: $x_2 \ge x_1 + 1$ and $2x_1 + 3x_2 \le 6$ leave only $x_1 = 0$, so $x_1 \le 0$ is the strongest such cut.

## Key takeaways

- A valid inequality keeps every integer point; a cut is a valid inequality that the current LP optimum breaks. Check validity on the dots and the cut property on the LP optimum.
- The convex hull is the rubber band around the integer points. Its corners are integer, so an LP over the hull has an integer optimum.
- Chvátal–Gomory: multiply by non-negative multipliers and add, round the left coefficients down, round the right side down. The result is always valid, not always a cut.
- A Gomory cut takes one fractional tableau row: $\sum f(\hat a_{ij}) x_j \ge f(\hat b_i)$ over the nonbasic variables. Mind negative entries: $f(-\tfrac{1}{10}) = \tfrac{9}{10}$.
- To draw a Gomory cut, replace each slack by its original constraint. To re-optimise, add the cut as a row with a negative right-hand side and use the dual simplex.
- Branch-and-cut is branch-and-bound with cuts at the nodes: the method solvers use.
- Preprocessing turns "if $x_1 = 1$ then…" deductions into valid inequalities; keep the fixed variable in the inequality.

## Words to know

| Term | Meaning |
|---|---|
| cut | A valid inequality that the current LP optimum violates, so adding it moves the LP optimum |
| valid inequality | An inequality satisfied by every feasible integer point |
| convex hull | The smallest convex region containing all feasible integer points; its corners are integer points |
| Chvátal–Gomory procedure | Combine constraints with non-negative multipliers, round the left coefficients down, round the right side down |
| multipliers | The non-negative weights $y_i$ used to combine $\le$ constraints |
| Gomory cut | The Chvátal–Gomory rounding applied to a fractional tableau row: $\sum f(\hat a_{ij}) x_j \ge f(\hat b_i)$ |
| fractional part | $f(a) = a - \lfloor a \rfloor$, always between 0 and 1 (Chapter 6) |
| branch-and-cut | Branch-and-bound that may add cuts to its subproblems |
| preprocessing | Analysing a model before solving: removing redundant parts, fixing variables, adding valid inequalities |

## What to skip

- **The duality proof of validity.** The proposition that an inequality is valid for an LP region exactly when some non-negative $y$ dominates it, proved with duality. The MAPs never ask it; the three steps of section 2 are what you use.
- **The algorithm framework.** The general cutting-plane pseudocode with cut pools and selection. Section 4's loop is enough.
- **Other cut families.** Disjunctive cuts and the improvements to Gomory's method are only named.
- **The web link for checking cuts.** A university page for checking Gomory cuts. Checking by hand, as in sections 1 and 3, is what the MAP needs.

## Practice

- **Warm-up:** the check questions in sections 1–3.
- Exercises 4–6 [EXR p2–3]. No official solutions; Claude's answers, checked by enumeration, are folded below.

> [!example]- Exercises 4–6, Claude-written answers (verified 2026-12-05)
> *Exercise 4* asks for the convex hulls of Exercise 3's problems, which [[l10-branch-and-bound|Chapter 10]] solves by branch-and-bound. First problem (max $3x_1 + 2x_2$): the hull's corners are $(0,0), (5,0), (4,2), (2,4), (0,5)$, so it is $2x_1 + x_2 \le 10$, $x_1 + x_2 \le 6$, $x_1 + 2x_2 \le 10$, $x_1, x_2 \ge 0$; its best corner $(4,2)$ is the integer optimum. Second problem (min $-3x_1 + x_2$): the region is open upwards. Its corners are $(0,4), (1,3), (2,5)$, and the points $(x_1, 4x_1 - 3)$ for $x_1 \ge 2$ all lie on one edge. The hull is $x_1 + x_2 \ge 4$, $x_2 \ge 2x_1 + 1$, $x_2 \ge 4x_1 - 3$, $x_1 \ge 0$, and its best corner $(2,5)$ gives $z = -1$.
>
> *Exercise 5* (max $x_1 + 10x_2$, $2x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 3$). LP optimum $(0, \tfrac32)$, $z = 15$. Integer points $(0,0), (1,0), (2,0), (0,1), (1,1)$.
>
> 5.1: (a) $3x_1 + 4x_2 \le 6$ is not valid ($(1,1)$ gives 7) and not a cut; (b) $-2x_1 + 2x_2 \le 1$ is not valid ($(0,1)$ gives 2), so not a cut; (c) $-2x_1 + 2x_2 \le 3$ is valid but not a cut (the LP optimum gives exactly 3); (d) $x_1 + 3x_2 \le 4$ is valid and a cut (4.5 > 4). 5.2: $x_2 \le 1$ from multipliers $(0, \tfrac12)$; $x_1 + x_2 \le 2$ from $(\tfrac13, \tfrac13)$. 5.3: the first Gomory cut (from the $x_2$ row or the $x_3$ row) is $x_2 \le 1$, and one dual-simplex pivot gives $(1, 1)$, $z = 11$, the integer optimum.
>
> *Exercise 6* (max $2x_1 + x_2$, $x_1 + 4x_2 \le 6$, $3x_1 + 4x_2 \le 10$). LP optimum $(\tfrac{10}{3}, 0)$, $z = \tfrac{20}{3}$. Integer points: $x_1 \le 3$ with $x_2 = 0$, $x_1 \le 2$ with $x_2 = 1$. 6.1: (a) $x_1 + x_2 \le 2$ is not valid ($(3,0)$) and so not a cut; (b) $-2x_1 + x_2 \le 1$ and (c) $x_2 \le 1$ are valid but not cuts; (d) $x_1 \le 3$ is valid and a cut. 6.2: $x_2 \le 1$ from $(\tfrac14, 0)$; $x_1 + x_2 \le 3$ from $(0, \tfrac13)$.

### Past MAPs: valid inequalities, cuts, convex hulls

Seven of the sixteen MAP papers since 2022 have this group, worth 25 points in total. Besides the ones worked above (the October 2025 MAP 1 also has [[map1-2025-10-03#Q6b|its own page]], and so do the [[map2-2022-10-31#I.1b|October 2022 MAP 2]], the [[map2-redo-2022-11-14#I.1b|November 2022 re-do]], the [[map1-2023-10-11#II.3a|October 2023 MAP 1]], the [[map2-2024-10-22#I.1b|October 2024 MAP 2]] and the [[map2-redo-2024-11-06#I.1b|November 2024 re-do]]):

> [!question] Past MAP: October 2023 MAP 1, question II.3 (2 + 2 points)
> The same instance as section 1's worked example (max $x_1 + 4x_2$, $2x_1 + 3x_2 \le 11$, $x_1 + x_2 \le 5$): (a) is $-3x_1 + x_2 \le 3$ valid and/or a cut? (b) the constraints of the convex hull?

> [!success]- Official answer
>
> *Source: [EXAMS p240]*
>
> **Answers: (a) valid and a cut; (b) the original constraints plus $x_2 \le 3$,** as in section 1. A note on the paper says version B asked about $-2x_1 + x_2 \le 2$ instead, with answer (d), neither valid nor a cut. *Why (Claude):* $(0,3)$ breaks it, so it isn't valid, and by definition a cut must be valid.

> [!question] Past MAP: November 2025 MAP 1 re-do, question 6(b) (2.5 points)
> Maximise $2x_1 + 5x_2$ subject to $2x_1 + 3x_2 \ge 6$ and $x_1 - x_2 \le -1$, non-negative integers. Present a valid inequality and justify.

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p292]*
>
> Rewrite the $\ge$ constraint as $-2x_1 - 3x_2 \le -6$ and add $x_1 - x_2 \le -1$ (multipliers 1 and 1): $-x_1 - 4x_2 \le -7$, valid by the Chvátal–Gomory procedure. Claude: the handwritten first line reads $\le 6$; it must be $\le -6$ for the sum to be $-7$. Part (a) of this question is the unbounded relaxation discussed in [[l02-lp-models-and-graphical-method|Chapter 2]], but a valid inequality exists all the same. A stronger answer is on [[map1-redo-2025-11-05#Q6b|the paper's page]].

- **Multiple choice on the definitions.** [[final-2021-11-25#II.4|November 2021, question II.4]] (1 point): a cut can be obtained with the Chvátal–Gomory procedure, and it is a valid inequality separating the MILP optimum from the LP optimum: both ticked [EXAMS p201]. [[map2-redo-2024-11-06#I.1c|November 2024 MAP 2 re-do, I.1(c)]] (2 points): the Chvátal–Gomory method generates valid inequalities, option (b), not "cuts" [EXAMS p274].
- **Chvátal–Gomory with given multipliers.** January 2013 final, question A3.1 (2.5 of 10 points): max $14x_1 + 18x_2$, $-x_1 + 3x_2 \le 6$, $7x_1 + x_2 \le 35$, multipliers $(\tfrac{7}{22}, \tfrac{1}{22})$ and $(\tfrac13, \tfrac{4}{21})$; then the new LP optimum graphically. Official answer: $x_2 \le 3$ and $x_1 + x_2 \le 8$; the new optimum is $(\tfrac{32}{7}, 3)$, and the second cut is redundant there [EXAMS p21–22]. (Rechecked by Claude: the old optimum was $(\tfrac92, \tfrac72)$ with $z = 126$; the new one has $z = 118$.)

### Older papers: Gomory cut plus dual simplex (scanned, handwritten answers)

Do the cut and its translation here, the re-optimisation as in Chapter 6:
- October 2015 first partial, question 3.1 (7 points): max $x_1 + 4x_2$, cut from the $x_2 = \tfrac52$ row, and draw it [EXAMS p89–94].
- January 2016 re-do, question 3.1 (7 points): cut from the $x_1 = \tfrac52$ row [EXAMS p101–107].
- October 2016 first partial, question 3.1 (7 points): cut from the $x_2$ row, draw it, name entering and leaving variables [EXAMS p116–121].
- January 2017 re-do, question 3.1 (7 points): max $7x_1 + 10x_2$, cut from the $x_2$ row [EXAMS p133–136].
- The 2012–2015 papers: see [[l06-dual-simplex-and-reoptimisation#Practice|Chapter 6's practice list]].

### Older papers: preprocessing

- October 2014 first partial, question 3.2 (2 points): a mixed problem with $y_j \le M x_j$ links; what follows from $x_1 = 0$, $x_2 = 0$ or $x_3 = 0$? The handwritten table concludes $x_1 = 0 \Rightarrow x_2 = x_3 = 1$, and $x_2 = 0$ or $x_3 = 0 \Rightarrow x_1 = 1$ [EXAMS p65]. Claude: it writes $y_2 = 20$ and $y_3 = 5$ where the constraints give $y_2 \ge 10$ and $y_3 \ge \tfrac{10}{3}$; the conclusions are unaffected.
- January 2015 re-do, question 3.2 (2 points): simplify a five-variable binary problem; no answer printed [EXAMS p78].

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. Valid inequalities, cuts, convex hull | W78 p36–39 |
| 2. Chvátal–Gomory procedure | W78 p40–43 |
| 3. Gomory cuts from a tableau | W78 p44–48 |
| 4. Cutting-plane algorithm | W78 p49–57 |
| 5. The old exam question | EXAMS p141, p167, p179 |
| 6. Branch-and-cut | W78 p58 |
| 7. Preprocessing | W78 p43, p59–61 |
| Putting it together | EXAMS p267–268, p273, p280 |
| Skipped (see What to skip) | W78 p32–35 (title and contents), p40 (duality proof), p54 (web link, other cuts), p56 (framework) |
