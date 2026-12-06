---
title: "Chapter 2 · Linear programming models and the graphical method"
type: lecture
chapter: 2
sources: [W12, W34, LPR, EXR, LPSOL, EXAMS, PROJ]
map: 1
tier: must
hours: 3
topics: []
tags: [lecture, linear-programming]
updated: 2026-12-05
---

> [!abstract] In this chapter
> You'll learn to turn a word problem into a linear program, rewrite any linear program in the tidy shapes algorithms expect, and solve one with two variables by drawing it. Seven MAPs since 2022 ask you to read an optimum off such a drawing; the modelling recipe and CPLEX's file format serve the group project. MAP 1. Time: about 3 hours.

## Before you start

- **Nothing from this course.** This is where it starts.
- **Straight lines in the plane.** Drawing a line $a_1x_1 + a_2x_2 = b$ through two of its points, and solving two linear equations in two unknowns (school maths, TMA4115).
- **The gradient from calculus.** The vector of partial derivatives, which points where a function grows fastest. Section 7 uses it once.

## What you'll be able to do

- Write a linear program from a short word problem, and again with sets, indices and parameters so it works for any data.
- Rewrite any linear program in inequality form or standard form.
- Draw the feasible region of a two-variable problem and find the optimum, by listing corners or by sliding the objective line, as the MAPs' LP-relaxation questions ask.
- Tell from a picture whether a problem is infeasible, unbounded or has multiple optima.
- Write a small model in CPLEX's `.lp` format and solve it.

## 1. From a word problem to a linear program

Wyndor Glass, the course's first example, plans two products made in batches: a glass door (product 1) and a window (product 2). The table gives each plant's hours per batch, its free hours per week, and the profit per batch.

| Plant | Hours per batch of doors | Hours per batch of windows | Hours available per week |
|---|---|---|---|
| 1 | 1 | 0 | 4 |
| 2 | 0 | 2 | 12 |
| 3 | 3 | 2 | 18 |
| Profit per batch | 3 | 5 | |

How many batches of each should Wyndor make per week to earn the most? Answer three questions, in this order.

**What you decide.** The batches of each product per week: call them $x_1$ (doors) and $x_2$ (windows). These unknowns are the **decision variables**. Write down what each one means and its unit, here "batches per week".

**What you want.** As much profit as possible: $z = 3x_1 + 5x_2$. The quantity you maximise or minimise is the **objective function**.

**What stops you.** The plant hours. In Plant 3, each door batch uses 3 hours and each window batch 2, and only 18 exist, so $3x_1 + 2x_2 \le 18$. Each such limit is a **constraint**: write one per limited resource. Putting it together:

$$
\begin{aligned}
\max\ z = {} & 3x_1 + 5x_2 \\
\text{subject to } & x_1 \le 4 && \text{(Plant 1)}\\
& 2x_2 \le 12 && \text{(Plant 2)}\\
& 3x_1 + 2x_2 \le 18 && \text{(Plant 3)}\\
& x_1,\ x_2 \ge 0 && \text{(non-negativity).}
\end{aligned}
$$

Plant 1 has no $x_2$ term because windows skip Plant 1: their coefficient is 0. The last line is the **non-negativity** constraint. Every number in the model, such as 3, 18 or 5, is a **parameter**: given data, not something you choose.

This model is a **linear program** (LP): choose numbers to maximise or minimise a linear objective, subject to linear constraints. *Linear* means every term is a number times a single variable: no products like $x_1x_2$, no powers. That restriction is what makes LPs easy to solve.

A plan that satisfies every constraint is a **feasible solution**: 1 batch of each, $(x_1, x_2) = (1, 1)$, is feasible, but 5 door batches aren't, because Plant 1 only has 4 hours. The feasible solution with the best objective value is the **optimal solution**. Sections 5–7 find it for Wyndor.

> [!tip] Claude's take: check the units
> Read each constraint with its units: hours per batch times batches gives hours, at most the hours available. If the two sides have different units, the constraint is wrong.

**What just happened.** Three questions (what you decide, what you want, what stops you) turned a story into a model. The usual slip is forgetting a resource, or forgetting non-negativity.

> [!question]- Check yourself: write the LP for EERT-GIF
> EERT-GIF makes two implant models. Model 1 needs 2 units of silicone, 1 machine hour and 1 hour on Robot 1. Model 2 needs 1 unit of silicone, 2 machine hours and 1 hour on Robot 2. Each day there are 18 units of silicone, 15 machine hours, 8 hours on Robot 1 and 6 on Robot 2. Model 1 earns 30 € and Model 2 earns 40 €.
>
> *Answer:* with $x_1$ and $x_2$ the implants of each model made per day: maximise $z = 30x_1 + 40x_2$ subject to $2x_1 + x_2 \le 18$ (silicone), $x_1 + 2x_2 \le 15$ (machine), $x_1 \le 8$ (Robot 1), $x_2 \le 6$ (Robot 2), $x_1, x_2 \ge 0$. [[l03-simplex-method|Chapter 3]] solves this one.

**How the MAP asks this:** MAP 1's modelling questions are integer models (Chapter 7) built with the same three questions, such as choosing the decision variables for placing Wi-Fi hotspots in the 2025 re-do [EXAMS p290].

*Sources: [W12 p48, p50–51], [LPR p6–7, p26–27]*

## 2. Writing the model once: sets, indices and parameters

Wyndor has two products and three plants; your project has hundreds of bike stations. Rather than rewrite the model whenever the data change, write it once in symbols and plug in the numbers later.

Take the course's CorkMaxPro story. The company makes products $P_1, \dots, P_n$ from resources $R_1, \dots, R_m$. One unit of product $j$ uses $a_{ij}$ units of resource $i$. There are $b_i$ units of resource $i$ available, and each unit of product $j$ sells for $c_j$ €. Which plan earns the most revenue?

To write this, you need two new words. A **set** is a named list of the things the model talks about: the products $P = \{P_1, \dots, P_n\}$ and the resources $R = \{R_1, \dots, R_m\}$. An **index** is a letter that runs through a set: $j = 1, \dots, n$ for products and $i = 1, \dots, m$ for resources. The parameters are then $b_i$, $a_{ij}$ and $c_j$, one number for each value of the indices.

The decision variable $x_j$ is the amount of product $j$ to make. The course calls $a_{ij}$ a **technological coefficient**: how much of resource $i$ one unit of product $j$ uses. With these symbols, the model is:

$$
\begin{aligned}
\max\ z = {} & \sum_{j=1}^{n} c_j x_j \\
\text{subject to } & \sum_{j=1}^{n} a_{ij} x_j \le b_i, && i = 1, \dots, m,\\
& x_j \ge 0, && j = 1, \dots, n.
\end{aligned}
$$

Read it out loud: revenue is the sum over all products of price times amount, and for each resource $i$, the amount all products use together can't exceed what's available. The tag "$i = 1, \dots, m$" means "one copy for every resource", so this one line stands for $m$ constraints.

Wyndor fits this pattern with $n = 2$ products and $m = 3$ plants. Its data are $c = (3, 5)$ and $b = (4, 12, 18)$, and the $a_{ij}$ are the table's hours: $a_{11} = 1$, $a_{12} = 0$, $a_{21} = 0$, $a_{22} = 2$, $a_{31} = 3$, $a_{32} = 2$. Plugging in $i = 3$ gives $a_{31}x_1 + a_{32}x_2 \le b_3$, which is $3x_1 + 2x_2 \le 18$, the Plant 3 constraint again.

**What just happened.** The model is now separate from the data: the same lines describe Wyndor or 10,000 products. A common confusion is the index order: in $a_{ij}$ the first index is the resource (row), the second the product (column).

> [!question]- Check yourself: CorkMaxPro has 40 products and 7 resources. How many decision variables and how many constraints does its model have?
> 40 decision variables, one per product. 7 resource constraints, one per resource, plus the 40 non-negativity constraints.

**How the MAP asks this:** past questions use exactly this notation. The same 2025 hotspot question has sets $I$ and $J$, a parameter $a_{ij}$, and answer options written as sums with a "for every $i$" tag [EXAMS p290].

*Sources: [W34 p19–21], [LPR p7]*

## 3. The four assumptions behind every LP

When is an LP a fair picture of reality? Wyndor's model quietly assumes four things. When one fails, an LP is the wrong tool, which is why most later chapters exist.

| Assumption | What it says | In Wyndor | When it fails (Claude's examples) |
|---|---|---|---|
| **Proportionality** | Each term is strictly proportional to its variable | Twice as many window batches use twice the hours and earn twice the profit | A fixed set-up cost paid as soon as $x_2 > 0$, or a volume discount ([[l08-modelling-tricks\|Chapter 8]] handles fixed costs) |
| **Additivity** | Each function is the sum of the separate contributions of the variables | Plant 3's hours are just door hours plus window hours | Making both products in the same week saves cleaning time, so a term like $x_1x_2$ appears |
| **Divisibility** | Variables may take fractional values | 2.5 batches is allowed | Only whole units make sense, such as trucks or yes/no decisions: integer programming (Chapters 7 and 10) |
| **Certainty** | All parameters are known constants | The profits 3 and 5 and the hours are exact | Prices or demand are uncertain; the course's models assume certainty throughout (Claude) |

> [!tip] Claude's take: the additivity wording
> The slide says a variable's contribution must be independent of "the values of this decision variable". The usual meaning, used here, is independent of the *other* variables: no interaction terms.

**What just happened.** Proportionality and additivity together make every function linear. Divisibility is the one you'll see broken most: MAP 1 is mostly about integer programs, which are LPs without divisibility.

> [!question]- Check yourself: which assumption fails?
> (a) Wyndor can only make whole batches. (b) Every week that any windows are made, Plant 2 needs 3 hours of set-up first.
>
> *Answer:* (a) divisibility. (b) proportionality: the hours used jump from 0 to 3 as soon as $x_2 > 0$, so they aren't proportional to $x_2$.

**How the MAP asks this:** no past paper asks about the assumptions directly. Divisibility failing is the reason behind every integer-programming question.

*Sources: [W12 p53]*

## 4. Forms of an LP and how to convert between them

Real models mix $\le$, $\ge$ and $=$ constraints, and some variables can be negative. Algorithms want one tidy shape: the simplex method ([[l03-simplex-method|Chapter 3]]), for example, works with equations. So you convert, without changing the answer.

In its **general form**, an LP maximises $\sum_j c_j x_j$; each constraint can be $\le$, $=$ or $\ge$; and each variable can be $\ge 0$, $\le 0$ or free. A **free variable** has no sign restriction: it may be positive, negative or zero. Two tidier shapes are used all the time:

- The **inequality form**: maximise, every constraint $\le$, every variable $\ge 0$. Wyndor is already in this form.
- The **standard form**: maximise, every constraint an equation, every variable $\ge 0$.

Careful: the course textbook (Hillier & Lieberman) calls the inequality form "standard form" (Claude). So read exam wording closely. Six moves convert anything into these shapes:

| You have | Replace it with | Why the answer doesn't change |
|---|---|---|
| minimise $z$ | maximise $-z$, then flip the sign of the optimal value | The plan that makes $z$ smallest makes $-z$ largest |
| a $\ge$ constraint | multiply both sides by $-1$ to get $\le$ | Multiplying by a negative number flips an inequality |
| an equation $a = b$ | the two inequalities $a \le b$ and $a \ge b$ | "Equal" means "not more and not less" |
| a free variable $x_j$ | $x_j' - x_j''$ with $x_j', x_j'' \ge 0$ | Every number is the difference of two non-negative numbers |
| a variable $x_j \le 0$ | $-x_j'$ with $x_j' \ge 0$ (Claude) | Same idea, one part only |
| a $\le$ constraint, when you need an equation | add a slack variable $\ge 0$ | The slack measures the unused amount ([[l03-simplex-method#3. From inequalities to equations: slack variables\|Chapter 3]]) |

There's also a compact way to write the inequality form, with vectors and a matrix: $\max\{c^\top x : Ax \le b,\ x \ge 0\}$. Here $c$ holds the objective coefficients, $x$ the variables, $A$ the technological coefficients (one row per constraint) and $b$ the right-hand sides. For Wyndor:

$$
c^\top = \begin{pmatrix} 3 & 5 \end{pmatrix}, \quad
A = \begin{pmatrix} 1 & 0 \\ 0 & 2 \\ 3 & 2 \end{pmatrix}, \quad
b = \begin{pmatrix} 4 \\ 12 \\ 18 \end{pmatrix}.
$$

"$Ax \le b$" compares row by row: row 3 says $3x_1 + 2x_2 \le 18$. So the matrix form says nothing new; it's shorthand for the sums in section 2.

### Worked example

*Claude's example.* Convert this LP to inequality form:

$$
\begin{aligned}
\min\ z = {} & x_1 + 3x_2 \\
\text{subject to } & x_1 + x_2 \ge 3\\
& x_1 - x_2 = 5\\
& x_1 \ge 0,\ x_2 \text{ free}.
\end{aligned}
$$

1. **Objective.** Minimising $z$ is maximising $-z$: $\max\ -x_1 - 3x_2$.
2. **The $\ge$ constraint.** Multiply by $-1$: $-x_1 - x_2 \le -3$.
3. **The equation.** Split it into $x_1 - x_2 \le 5$ and $x_1 - x_2 \ge 5$, then flip the second: $-x_1 + x_2 \le -5$.
4. **The free variable.** Replace $x_2$ by $x_2' - x_2''$ everywhere, with both parts $\ge 0$.

The result, with every variable non-negative:

$$
\begin{aligned}
\max\ {} & -x_1 - 3x_2' + 3x_2'' \\
\text{subject to } & -x_1 - x_2' + x_2'' \le -3\\
& \phantom{-}x_1 - x_2' + x_2'' \le 5\\
& -x_1 + x_2' - x_2'' \le -5\\
& x_1,\ x_2',\ x_2'' \ge 0.
\end{aligned}
$$

Check it by solving the original by hand. The equation says $x_2 = x_1 - 5$. Substituting into the first constraint gives $x_1 + x_1 - 5 \ge 3$, so $x_1 \ge 4$. The objective becomes $x_1 + 3(x_1 - 5) = 4x_1 - 15$, which is smallest at $x_1 = 4$. So the optimum is $x_1 = 4$, $x_2 = -1$ and $z = 1$.

In the new form that's $x_1 = 4$, $x_2' = 0$, $x_2'' = 1$: all three constraints hold, the objective is $-1$, and flipping the sign gives $z = 1$ again. The free variable mattered: wrongly requiring $x_2 \ge 0$ would give the worse plan $(5, 0)$ with $z = 5$.

**What just happened.** Each move changes how the LP looks, never its answer. The step people forget is the last one: after solving a converted minimisation, flip the sign back.

> [!question]- Check yourself: put exercise R1(e) in inequality form
> Minimise $3x_1 + 5x_2$ subject to $2x_1 + 3x_2 \le 6$, $x_1 + x_2 \ge 2$, $x_1, x_2 \ge 0$.
>
> *Answer:* maximise $-3x_1 - 5x_2$ subject to $2x_1 + 3x_2 \le 6$ and $-x_1 - x_2 \le -2$, with $x_1, x_2 \ge 0$. The optimal value of the new problem is minus the original's.

**How the MAP asks this:** the 2025 MAP 1 re-do's question 4 (2 points) asks what an LP in "standard maximisation form" needs before the simplex method can start [EXAMS p291]; [[l04-simplex-tableau#Practice|Chapter 4's practice]] answers it.

*Sources: [LPR p6–12], [W12 p58]*

## 5. Drawing a constraint

With two variables, every plan is a point $(x_1, x_2)$ in the plane. So you can *see* the problem: which points does each constraint allow?

An equation like $x_1 - 2x_2 = 0$ is a straight line, the constraint's **boundary line**. An inequality like $x_1 - 2x_2 \ge 0$ keeps every point on one side of that line, including the line itself. That set is a **half-plane**. Here's a reliable recipe for drawing one (Claude):

1. Replace the inequality sign by "=" to get the boundary line.
2. Find two points on it. The easiest are where it crosses the axes: set $x_1 = 0$ and solve for $x_2$, then set $x_2 = 0$ and solve for $x_1$. If the line passes through the origin, use the origin and one other point.
3. Pick a **test point** that isn't on the line, usually the origin $(0, 0)$, and plug it into the inequality. If it holds, keep the side with the test point. If it fails, keep the other side.
4. Mark the kept side with shading or small arrows.

### Worked example: one constraint

Take $x_1 - 2x_2 \ge 0$. The boundary $x_1 - 2x_2 = 0$, that is $x_2 = 0.5x_1$, passes through the origin and rises 0.5 for every step of 1 to the right, so it also passes through $(2, 1)$. The origin lies on the line, so it can't be the test point. Try $(3, 1)$: $3 - 2 \times 1 = 1 \ge 0$ holds, so the constraint keeps the side containing $(3, 1)$, below the line.

![[l02-half-plane.svg]]
*The half-plane $x_1 - 2x_2 \ge 0$ (shaded), with boundary slope $\Delta x_2 / \Delta x_1 = 0.5$ and two test points. Redrawn from the LP review slides.*

### Worked example: Wyndor's region

Now draw all of Wyndor's constraints. Plant 1, $x_1 \le 4$, has the vertical boundary $x_1 = 4$; the origin passes ($0 \le 4$), so keep the left side. Plant 2, $2x_2 \le 12$, has the horizontal boundary $x_2 = 6$; keep the side below it.

Plant 3, $3x_1 + 2x_2 \le 18$, crosses the axes at $(0, 9)$ (set $x_1 = 0$: $2x_2 = 18$) and $(6, 0)$ (set $x_2 = 0$: $3x_1 = 18$). The origin passes ($0 \le 18$), so keep the side with the origin. Non-negativity keeps you in the top-right quarter of the plane.

The **feasible region** is where all the kept sides overlap: every plan that satisfies every constraint. For Wyndor it's a five-sided shape. The points where two of its boundary lines meet are its **corner points**, or corners for short: $(0,0)$, $(4,0)$, $(4,3)$, $(2,6)$ and $(0,6)$.

![[l02-wyndor-region.svg]]
*Wyndor's feasible region, each corner's profit, and the side each constraint keeps (arrows). Hollow red points are crossings outside the region. Claude's drawing of the Weeks 1–2 example.*

**What just happened.** The feasible region is the overlap of half-planes: a polygon without dents, possibly open on one side (section 8). A common slip is assuming "$\ge$" means "above the line". It depends on the signs, so always use a test point.

> [!question]- Check yourself: which side does $-3x_1 - 2x_2 \le -8$ keep? (From exercise R1(b).)
> The boundary crosses the axes at $(0, 4)$ and $(\tfrac83, 0)$. Test the origin: $0 \le -8$ is false. So the constraint keeps the side *away* from the origin. That makes sense: multiplied by $-1$, it reads $3x_1 + 2x_2 \ge 8$.

**How the MAP asks this:** MAP figures draw the boundary lines but don't shade the region, so you must work out which side each constraint keeps [EXAMS p280, p292].

*Sources: [LPR p13, p28], [W12 p59]*

## 6. Finding the optimum by listing the corners

The region holds infinitely many plans. Which is best? The key fact: if an LP has an optimal solution at all, at least one corner point is optimal ([[l03-simplex-method#2. The big idea: walk along the corners|Chapter 3, section 2]] explains why). So you only need to compare the corners.

### The method

The course calls this the **naive method**:

1. Draw the constraints and the feasible region.
2. Find the coordinates of every corner. Each corner is where two boundary lines cross, so solve their two equations together.
3. Evaluate the objective at each corner.
4. Pick the best.

### Worked example: Wyndor

Two corners need a little algebra. At $(4, 3)$, the lines $x_1 = 4$ and $3x_1 + 2x_2 = 18$ cross: substituting gives $12 + 2x_2 = 18$, so $x_2 = 3$. At $(2, 6)$, the lines $x_2 = 6$ and $3x_1 + 2x_2 = 18$ cross: $3x_1 + 12 = 18$, so $x_1 = 2$. The other corners lie on the axes.

| Corner | Lines that cross there | $z = 3x_1 + 5x_2$ |
|---|---|---|
| (0, 0) | $x_1 = 0$, $x_2 = 0$ | 0 |
| (4, 0) | $x_1 = 4$, $x_2 = 0$ | 12 |
| (4, 3) | $x_1 = 4$, $3x_1 + 2x_2 = 18$ | 27 |
| (2, 6) | $2x_2 = 12$, $3x_1 + 2x_2 = 18$ | **36** |
| (0, 6) | $x_1 = 0$, $2x_2 = 12$ | 30 |

The best corner is $(2, 6)$ with $z = 36$: make 2 batches of doors and 6 of windows per week. CPLEX finds the same answer (section 9).

### Without a picture

You can also run it without drawing: solve every pair of boundary lines, including the axes $x_1 = 0$ and $x_2 = 0$, and keep a solution only if it satisfies every constraint. With $n = 2$ variables and $m$ constraints there are $m + n$ lines, so $\binom{m+n}{n}$ pairs.

Wyndor has $\binom{5}{2} = 10$ pairs. Five give the corners in the table. Three give crossings outside the region, such as $(4, 6)$, which needs $3 \times 4 + 2 \times 6 = 24$ Plant 3 hours when only 18 exist. Two pairs are parallel and never cross: $x_1 = 0$ with $x_1 = 4$, and $x_2 = 0$ with $x_2 = 6$.

That's why the method is called naive: the count explodes as models grow. The simplex method (Chapter 3) visits only a few corners.

**What just happened.** If an optimum exists, some corner is optimal, so checking corners is enough. The common slip is treating every crossing of two lines as a corner: check it's feasible first.

> [!question]- Check yourself: solve exercise R1(c) by listing corners
> Maximise $x_1 + 10x_2$ subject to $2x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 3$, $x_1, x_2 \ge 0$.
>
> *Answer:* the corners are $(0, 0)$ with $z = 0$; $(2, 0)$ with $z = 2$; the crossing of the two constraints, $(\tfrac53, \tfrac23)$, with $z = \tfrac{25}{3}$; and $(0, \tfrac32)$ with $z = 15$. The best is $(0, \tfrac32)$, $z = 15$, matching the official solution. The crossings $(0, 4)$ and $(3, 0)$ break the other constraint, so they aren't corners.
>
> *Source: [LPSOL p7]*

**How the MAP asks this:** the options in section 7's MAP question are corners and other points, some of them infeasible. Checking feasibility and comparing values, as here, confirms what you read off the picture.

*Sources: [LPR p29–30, p46], [W12 p55, p61]*

## 7. Finding the optimum by sliding the objective line

Listing corners needs the coordinates of every corner. The **gradient method** needs one picture and the coordinates of just one corner.

All plans with the same profit lie on one straight line: every plan with $3x_1 + 5x_2 = 15$ earns 15. The course calls such a line an **objective function line** (textbooks say iso-profit line; Claude). Lines for different profits are parallel, and higher profits lie further up and to the right.

Which way is "better"? The gradient of $z = 3x_1 + 5x_2$, its vector of partial derivatives, is just its coefficients, $(3, 5)$. It points where $z$ grows fastest and is perpendicular to the objective function lines. So raising the profit means sliding the line in the gradient's direction.

### The method (maximisation)

1. Draw the constraints and the feasible region.
2. Pick a feasible point, usually the origin.
3. Draw the gradient $(c_1, c_2)$ as an arrow from that point.
4. Draw the objective function line through the point, perpendicular to the gradient. Through the origin, it's $c_1x_1 + c_2x_2 = 0$.
5. Slide parallel copies of the line in the direction of the gradient until it last touches the region. That last point is the optimum.
6. *(Claude)* Name the two boundary lines that cross there and solve their equations. A drawing is never precise enough to read off a value like $\tfrac{19}{4}$.

### Worked example: Wyndor

The gradient is $(3, 5)$. The line through the origin, $3x_1 + 5x_2 = 0$, touches the region only at $(0, 0)$. Slide it: $z = 15$ passes through $(5, 0)$ and $(0, 3)$, and $z = 30$ through $(10, 0)$ and the corner $(0, 6)$. The last point the sliding line touches is the corner where $x_2 = 6$ meets $3x_1 + 2x_2 = 18$: $(2, 6)$ with $z = 36$, as in section 6.

![[l02-wyndor-gradient.svg]]
*Objective function lines for $z = 15$, 30 and 36 (dashed), and the gradient $(3, 5)$ (orange). Sliding in the gradient's direction, the last point of the region touched is $(2, 6)$. Redrawn in the style of the Weeks 1–2 slides.*

### Minimisation

To minimise, slide the line the other way, against the gradient. Take exercise R1(e): minimise $3x_1 + 5x_2$ subject to $2x_1 + 3x_2 \le 6$, $x_1 + x_2 \ge 2$, $x_1, x_2 \ge 0$. Its region is the triangle with corners $(2, 0)$, $(3, 0)$ and $(0, 2)$. Sliding against $(3, 5)$, the last point touched is $(2, 0)$, with $z = 6$. That's the official answer [LPSOL p13].

> [!tip] Claude's take: when the picture is too close to call
> Compute $z$ at the corner you picked and at its two neighbouring corners. If both neighbours are worse, you're done (Chapter 3, section 2, fact 3). That's three evaluations, not a full corner list.

**What just happened.** The gradient tells you *which* corner wins; algebra gives its exact coordinates. Two common slips: taking the gradient from a constraint instead of the objective, and drawing the objective line along the gradient instead of perpendicular to it.

> [!question]- Check yourself: solve exercise R1(a) with the gradient method
> Maximise $3x_1 + 2x_2$ subject to $2x_1 + 5x_2 \le 25$, $5x_1 + 2x_2 \le 25$, $x_1 + x_2 \le 7$, $x_1, x_2 \ge 0$.
>
> *Answer:* sliding along $(3, 2)$, the last corner touched is where $5x_1 + 2x_2 = 25$ meets $x_1 + x_2 = 7$. Subtract twice the second from the first: $3x_1 = 11$, so $x_1 = \tfrac{11}{3}$, $x_2 = \tfrac{10}{3}$ and $z = \tfrac{53}{3}$, as in the official solution. Its neighbours $(5, 0)$ and $(\tfrac{10}{3}, \tfrac{11}{3})$ give 15 and $\tfrac{52}{3}$, both worse.
>
> *Source: [LPSOL p1]*

### The MAP version

The MAPs give you an integer program, one whose variables must be whole numbers, with its lines drawn. They ask for the optimum of its **LP relaxation**: the same problem with the integer requirement dropped, an ordinary LP. So it's this section's method; only the region and the sliding are left to you.

> [!question] Exam-style question (2025 MAP 1, question 6a, 1.5 points)
> Maximise $2x_1 + 5x_2$ subject to $2x_1 + 3x_2 \le 6$ and $x_1 - x_2 \ge -1$, with $x_1, x_2$ non-negative integers. A figure draws both boundary lines and the dotted objective function line $2x_1 + 5x_2 = 0$. The solution of the LP relaxation is:
> (a) $(\tfrac35, \tfrac85)$. (b) $(3, 0)$. (c) $(0, 2)$. (d) $(0, 1)$.
>
> *Source: [EXAMS p280]*

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p277]*
>
> **(a).** The origin passes both tests ($0 \le 6$ and $0 \ge -1$), so the region is the four-sided shape below both lines, with corners $(0, 0)$, $(3, 0)$, $(0, 1)$ and the crossing of the two lines. The gradient $(2, 5)$ points steeply upwards, so the sliding line last touches that crossing. With $x_2 = x_1 + 1$, the line $2x_1 + 3x_2 = 6$ gives $5x_1 + 3 = 6$, so $x_1 = \tfrac35$, $x_2 = \tfrac85$ and $z = \tfrac{46}{5}$.
>
> *Why (Claude):* the neighbours $(3, 0)$ and $(0, 1)$ give 6 and 5, both worse. (c) $(0, 2)$ isn't feasible: $0 - 2 = -2 < -1$.

**How the MAP asks this:** exactly as above, in seven of the sixteen MAPs of 2022–2025, for 1–1.5 points (all listed in Practice).

*Sources: [LPR p31–32], [W12 p63–64]*

## 8. When there's no single best point

So far each problem had one optimal corner. A picture can show three other outcomes:

| What you see | Name | What it means |
|---|---|---|
| The half-planes have no point in common | infeasible | No plan satisfies every constraint |
| The region runs off to infinity, and the objective line can slide forever in the improving direction | unbounded | The objective can be made as large as you like |
| The sliding line's last contact is a whole edge | multiple optima | Every point of that edge is optimal |

### Infeasible

A problem is **infeasible** when no point satisfies every constraint at once. *Claude's example:* Wyndor's marketing team demands at least 7 batches of windows, $x_2 \ge 7$, but Plant 2 allows at most 6. The half-planes don't overlap, so there's no solution: two requirements contradict each other.

![[l02-infeasible.svg]]
*Claude's example: the three plants keep the orange region and $x_2 \ge 7$ keeps the purple one. They share no point.*

### Unbounded

A problem is **unbounded** when the objective can be pushed as far as you like without leaving the region. The 2025 MAP 1 re-do reused section 7's MAP question with both inequality signs reversed. Its question 6, as printed:

$$
\begin{aligned}
\max\ z = {} & 2x_1 + 5x_2 \\
\text{subject to } & 2x_1 + 3x_2 \ge 6\\
& x_1 - x_2 \le -1\\
& x_1,\ x_2 \ge 0.
\end{aligned}
$$

Both constraints keep the side away from the origin ($0 \ge 6$ and $0 \le -1$ both fail), so the region lies above both lines and is open upwards. Slide the objective line along its gradient $(2, 5)$: however far it goes, it still crosses the region. For instance, $(0, t)$ is feasible for every $t \ge 2$ and earns $z = 5t$, so $z$ has no maximum.

![[l02-unbounded.svg]]
*The 2025 MAP 1 re-do's question 6 as printed. The region (orange) is open upwards, and the objective function lines (dashed) can slide up forever.*

Beware of the naive method here: it would offer the corner $(0, 2)$ with $z = 10$, but corner listing assumes an optimum exists. The course's theorem says either the maximum is reached at a corner, or the objective has no finite maximum.

An open region doesn't always mean an unbounded problem. *Minimise* $2x_1 + 5x_2$ over the same region and the line, sliding against the gradient, stops at the corner $(\tfrac35, \tfrac85)$. Exercise R1(b) is the same story: an open region with a finite minimum at $(\tfrac{29}{22}, \tfrac{89}{44})$ [LPSOL p4].

### Multiple optima

A problem has **multiple optima** when more than one feasible point reaches the best value. In a picture, the objective function line is parallel to an edge, so the sliding line's last contact is that whole edge.

The 2025 MAP 1 re-do's question 7 shows this. Its LP relaxation maximises $3x_1 + 2x_2$ subject to $3x_1 + 2x_2 \le 7$ and $4x_1 + 4x_2 \le 11$, with $x_1, x_2 \ge 0$. The objective has the same coefficients as the first constraint, so its lines are parallel to that edge. And no feasible point earns more than 7, because that constraint says so.

So every feasible point on that edge is optimal. The edge runs from $(\tfrac73, 0)$ to where it meets $x_1 + x_2 = \tfrac{11}{4}$ (the second constraint divided by 4). Subtracting twice that from $3x_1 + 2x_2 = 7$ gives $x_1 = \tfrac32$, so $x_2 = \tfrac54$. The paper's tree reports $(\tfrac73, 0)$, one of the two optimal corners [EXAMS p293].

![[l02-multiple-optima.svg]]
*The LP relaxation of the 2025 MAP 1 re-do's question 7. The objective function line through the origin (dotted) is parallel to the edge $3x_1 + 2x_2 = 7$, so every point of the red edge is optimal.*

**What just happened.** Infeasible means no region, unbounded means the line slides forever, and multiple optima means it stops on an edge. [[l04-simplex-tableau#4. When things go differently: the special cases|Chapter 4, section 4]] shows the same cases in a tableau.

> [!question] Exam-style question (2025 MAP 1 re-do, question 6a, 1.5 points)
> For the unbounded example above with $x_1, x_2$ required to be non-negative integers, the solution of the LP relaxation is:
> (a) $(\tfrac35, \tfrac85)$. (b) $(0, 1)$. (c) $(0, 2)$. (d) The problem is unbounded.
>
> *Source: [EXAMS p292]*

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p289, p292]*
>
> **Answer: (d).** It's the letter in the answer table on the paper's cover. As shown above, $(0, t)$ is feasible with $z = 5t$ for every $t \ge 2$.
>
> *Why (Claude):* (b) isn't feasible: $2 \times 0 + 3 \times 1 = 3 < 6$. (c) is a corner but not optimal: the naive-method trap. (a) answered section 7's version, before the signs were reversed. The re-do also added "unbounded" as an option and changed part (b) from cutting off the relaxation's optimum to giving any valid inequality, and the official key confirms (d). See [[gaps]].

**How the MAP asks this:** question 6a above. Older papers ask whether a branch-and-bound problem has alternative optima ([[l10-branch-and-bound|Chapter 10]]).

*Sources: [LPR p33, p46, p70–71, p92], [EXAMS p292–293]*

## 9. Solving an LP with CPLEX

Real models have thousands of variables, so you hand them to a solver. The course uses IBM's CPLEX, and the project submission should include your solver files [PROJ p1]. The simplest input is a text file in CPLEX's `.lp` format. Here's Wyndor, saved as `wyndorex.lp`:

```text
maximize
 obj: 3 x1 + 5 x2
subject to
 plant1: x1 <= 4
 plant2: 2 x2 <= 12
 plant3: 3 x1 + 2 x2 <= 18
end
```

It reads like the model on paper: the sense (`maximize` or `minimize`), the labelled objective (`obj:`), then after `subject to` one labelled constraint per line, variables on the left and the number on the right, and finally `end`. Variables are $\ge 0$ unless you say otherwise, as CPLEX confirms when it displays the model.

In CPLEX's interactive optimizer, four commands do the rest:

- `read wyndorex.lp` loads the file.
- `display problem all` prints the model back, so you can check for typos.
- `optimize` solves it.
- `display solution variables x1` prints the value of $x_1$ (likewise for `x2`).

For Wyndor, CPLEX reports an objective of 36 with $x_1 = 2$ and $x_2 = 6$, the corner found by drawing. You can also type a model straight in with the `enter` command, and save the model you're working on with `write wyndorex.lp` (Claude: `write` isn't in the course material).

> [!tip] Claude's take: what you'll need for the project
> The course's only `.lp` file is this continuous LP. Integer models need extra sections between the constraints and `end`: `bounds` (for example `x3 free` or `0 <= x4 <= 10`), `general` (integer variables) and `binary` (0–1 variables). Check the CPLEX documentation before relying on these details.

**What just happened.** A `.lp` file is the model in plain text. Solving a tiny version by hand first is a good test that your file says what you meant (Claude).

> [!question]- Check yourself: the 2015 re-do's CPLEX question
> Write a `.lp` file for the LP relaxation of: maximise $12x_1 + 10x_2$ subject to $9x_1 + 6x_2 \le 36$, $9x_1 + 11x_2 \le 45$, $x_1, x_2 \ge 0$. Which commands solve it, and what should CPLEX report?
>
> *Claude-written answer (the paper has no official answer):* the file is `maximize`, `obj: 12 x1 + 10 x2`, `subject to`, `c1: 9 x1 + 6 x2 <= 36`, `c2: 9 x1 + 11 x2 <= 45`, `end`. Then `read` it, check it with `display problem all`, `optimize`, and `display solution variables`.
>
> By hand: subtracting the first constraint from the second gives $5x_2 = 9$, so the crossing is $(2.8, 1.8)$ with $z = 51.6$. The other corners, $(4, 0)$ and $(0, \tfrac{45}{11})$, give 48 and about 40.9, so CPLEX should report $z = 51.6$.
>
> *Source: [EXAMS p75]*

**How the MAP asks this:** it doesn't. Papers from 2014–2018 often asked how to enter, save, display and solve a model with CPLEX, as in the 2015 1st re-do [EXAMS p75], but no MAP since 2022 has. The main use is the project.

*Sources: [W12 p54–55], [PROJ p1]*

## Putting it together

The 2013 1st partial's question 2.1 runs a graphical branch-and-bound ([[l10-branch-and-bound|Chapter 10]]) that starts from this LP relaxation. Try it on paper first.

$$
\begin{aligned}
\max\ z = {} & 5x_1 + 5x_2 \\
\text{subject to } & -2x_1 + 4x_2 \le 14 && (1)\\
& 2x_1 + 6x_2 \le 30 && (2)\\
& 7x_1 - 3x_2 \le 23 && (3)\\
& x_1,\ x_2 \ge 0.
\end{aligned}
$$

**Step 1: draw each constraint.** Line (1) passes through $(0, 3.5)$ and $(5, 6)$; its other axis crossing, $x_1 = -7$, is off the chart. Line (2) crosses the axes at $(0, 5)$ and $(15, 0)$. Line (3) passes through $(\tfrac{23}{7}, 0)$ and $(5, 4)$. The origin passes all three tests, so each constraint keeps the side with the origin.

**Step 2: the region and its corners.** The overlap is a five-sided region with corners $(0, 0)$, $(\tfrac{23}{7}, 0)$, the crossing of (2) and (3), the crossing of (1) and (2), and $(0, \tfrac72)$.

**Step 3: slide the objective line.** The gradient is $(5, 5)$, pointing diagonally up and to the right, so the objective function lines have slope $-1$. Sliding them outwards, the last point touched is the corner where (2) meets (3).

![[l02-exam-2013-relaxation.svg]]
*The 2013 relaxation: three constraints, the feasible region, the gradient $(5, 5)$ and two objective function lines. The last corner touched is $(\tfrac{19}{4}, \tfrac{41}{12})$. Redrawn from the exam's answer grid.*

**Step 4: exact coordinates.** From (2), $x_1 = 15 - 3x_2$. Substitute into (3): $7(15 - 3x_2) - 3x_2 = 23$, so $105 - 24x_2 = 23$ and $x_2 = \tfrac{82}{24} = \tfrac{41}{12} \approx 3.42$. Then $x_1 = 15 - \tfrac{41}{4} = \tfrac{19}{4} = 4.75$. The value is $z = 5\left(\tfrac{57}{12} + \tfrac{41}{12}\right) = 5 \times \tfrac{98}{12} = \tfrac{245}{6} \approx 40.83$.

**Step 5: check the neighbours.** The neighbouring corners are $(\tfrac{23}{7}, 0)$ with $z = \tfrac{115}{7} \approx 16.4$, and the crossing of (1) and (2). Adding (1) and (2) gives $10x_2 = 44$, so that corner is $(\tfrac95, \tfrac{22}{5})$ with $z = 31$. Both are worse, so $(\tfrac{19}{4}, \tfrac{41}{12})$ is optimal.

This matches the official answer, whose root node shows $z = 40.83$, $x_1 = 4.75$, $x_2 = 3.42$ [EXAMS p35]. At the optimum, constraints (2) and (3) hold with equality. A constraint like that is a **binding constraint**: binding constraints are what stop you from doing better. Constraint (1) has room to spare.

*Sources: [EXAMS p34–35]*

## Key takeaways

- Build an LP from what you decide (variables, with units), what you want (objective) and what stops you (constraints, plus non-negativity).
- Write big models once with sets, indices and parameters: $\max \sum_j c_j x_j$ subject to $\sum_j a_{ij} x_j \le b_i$ for every $i$.
- An LP assumes proportionality, additivity, divisibility and certainty. Drop divisibility and you have an integer program.
- Any LP converts to inequality or standard form with the moves in section 4. After solving a converted minimisation, flip the sign back.
- Draw each boundary line and pick its side with a test point; the overlap is the feasible region. An optimum, if one exists, is at a corner.
- Find it by listing corners, or by sliding the objective function line along the gradient (against it to minimise), then solve the two crossing lines exactly. That's the MAPs' LP-relaxation question.
- No overlap means infeasible; sliding forever means unbounded; stopping on an edge means multiple optima.

## Words to know

| Term | Meaning |
|---|---|
| decision variables | The unknowns you choose ($x_1$, $x_2$), each with a meaning and a unit |
| objective function | The quantity to maximise or minimise ($z$) |
| constraint | A limit the variables must respect, such as $3x_1 + 2x_2 \le 18$ |
| non-negativity | The constraint that a variable can't be negative ($x_j \ge 0$) |
| parameter | A number the model takes as given data ($c_j$, $a_{ij}$, $b_i$) |
| linear program | Maximise or minimise a linear objective subject to linear constraints (LP for short) |
| feasible solution | A choice of values that satisfies every constraint |
| optimal solution | A feasible solution with the best objective value |
| set | A named list of the things a model talks about (products, resources) |
| index | A letter that runs through a set's members ($j = 1, \dots, n$) |
| technological coefficient | $a_{ij}$: how much of resource $i$ one unit of activity $j$ uses |
| proportionality | Each term is strictly proportional to its variable |
| additivity | Each function is the sum of the separate contributions of the variables, with no interaction terms |
| divisibility | Variables may take fractional values |
| certainty | All parameters are known constants |
| general form | An LP whose constraints may be $\le$, $=$ or $\ge$ and whose variables may be $\ge 0$, $\le 0$ or free |
| free variable | A variable with no sign restriction |
| inequality form | A maximisation with only $\le$ constraints and non-negative variables |
| standard form | A maximisation with only equations and non-negative variables (in the course's naming) |
| boundary line | The line you get by replacing a constraint's inequality sign with "=" |
| half-plane | All points on one side of a line, including the line: what one inequality keeps |
| test point | A point not on the boundary line, plugged in to see which side a constraint keeps |
| feasible region | All points that satisfy every constraint |
| corner points | Points of the feasible region where two boundary lines meet; an optimum, if one exists, is at one of them |
| naive method | Evaluate the objective at every corner point and pick the best |
| gradient method | Slide the objective function line in the direction of the gradient (against it to minimise) until it last touches the region |
| objective function line | All points with the same objective value; perpendicular to the gradient (also called an iso-profit line) |
| infeasible | No point satisfies every constraint |
| unbounded | The objective can be improved without limit inside the feasible region |
| multiple optima | More than one feasible point reaches the optimal value |
| LP relaxation | The same problem with its integer requirements dropped: an ordinary LP |
| binding constraint | A constraint that holds with equality at the optimum |

## What to skip

- **Function vocabulary:** the Weeks 1–2 slide on the domain, codomain, image and surjectivity of the objective function. Notation, never examined.
- **The 3-D plots:** the objective drawn above the feasible region. The 2-D picture with objective function lines carries the same information.
- **Convexity theory:** convex sets, polyhedra and the global-optimum theorem in the LP review. Keep the two consequences used here and in Chapter 3: an optimum, if one exists, is at a corner, and a corner better than its neighbours is optimal.

## Practice

**Exercise R1, primal parts.** Solve R1(a)–(e) graphically [EXR p1]; the dual parts belong to Chapter 5. Sections 6–7 work (a), (c) and (e), so do (b) and (d) from scratch.

> [!success]- Official answers to R1 (primal solutions)
>
> *Source: [LPSOL p1, p4, p7, p10, p13]*
>
> (a) $x_1 = \tfrac{11}{3}$, $x_2 = \tfrac{10}{3}$, $z = \tfrac{53}{3}$. (b) $x_1 = \tfrac{29}{22}$, $x_2 = \tfrac{89}{44}$, $z = -\tfrac{85}{44}$, where $16x_1 - 4x_2 = 13$ meets $-3x_1 - 2x_2 = -8$; the region is open. (c) $x_1 = 0$, $x_2 = \tfrac32$, $z = 15$. (d) $x_1 = \tfrac{10}{3}$, $x_2 = 0$, $z = \tfrac{20}{3}$. (e) $x_1 = 2$, $x_2 = 0$, $z = 6$. All five were re-checked by Claude by listing every corner with exact fractions.

**The slides' hexagon.** The objective $2x_1 + x_2$ over the six-sided region with corners $(3,1)$, $(5,3)$, $(4,6)$, $(2,7)$, $(1,6)$ and $(1,3)$. Find the maximum by the naive method, then write down the six constraints whose boundary lines form the hexagon.

> [!success]- Answer
>
> *Source: [W12 p60, p63]*
>
> The values are 7, 13, 14, 11, 8 and 5: the maximum is $z = 14$ at $(4, 6)$, as on the slide. *Claude's constraints*, edge by edge: $x_1 - x_2 \le 2$, $3x_1 + x_2 \le 18$, $x_1 + 2x_2 \le 16$, $-x_1 + x_2 \le 5$, $x_1 \ge 1$ and $x_1 + x_2 \ge 4$. Each passes through its two corners, and all six corners satisfy all six constraints.

**Past MAPs: the LP relaxation of a drawn integer program.** The MAP question of section 7, in all seven papers that asked it. Each is multiple choice, with the lines drawn for you. Every problem maximises, with $x_1, x_2 \ge 0$.

| MAP, question, page | Points | Objective; constraints | LP-relaxation optimum |
|---|---|---|---|
| [[map1-2022-10-17#II.3a\|2022 MAP 1, II.3a]], p216 | 1.5 | $x_1 + 8x_2$; $2x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 3$ | $(0, \tfrac32)$, $z = 12$ (official) |
| [[map2-2022-10-31#I.1a\|2022 MAP 2, I.1a]], p219 | 1 | $4x_1 + x_2$; $3x_1 + 2x_2 \le 5$, $x_1 + x_2 \le 2$ | $(\tfrac53, 0)$, $z = \tfrac{20}{3}$ (official) |
| [[map2-redo-2022-11-14#I.1a\|2022 MAP 2 re-do, I.1a]], p231 | 1 | $x_1 + 4x_2$; $2x_1 + 3x_2 \le 11$, $x_1 + x_2 \le 5$ | $(0, \tfrac{11}{3})$, $z = \tfrac{44}{3}$ (official) |
| [[map2-2024-10-22#I.1a\|2024 MAP 2, I.1a]], p267 | 1 | $2x_1 + 5x_2$; $2x_1 + 3x_2 \le 6$, $x_1 - x_2 \ge -1$ | $(\tfrac35, \tfrac85)$, $z = \tfrac{46}{5}$ (official) |
| [[map2-redo-2024-11-06#I.1a\|2024 MAP 2 re-do, I.1a]], p273 | 1 | $5x_1 + x_2$; $2x_1 + 3x_2 \le 6$, $x_1 - x_2 \le -1$ | $(\tfrac35, \tfrac85)$, $z = \tfrac{23}{5}$ (official) |
| [[map1-2025-10-03#Q6a\|2025 MAP 1, 6a]], p280 | 1.5 | as 2024 MAP 2 (section 7) | $(\tfrac35, \tfrac85)$, $z = \tfrac{46}{5}$ (official) |
| [[map1-redo-2025-11-05#Q6a\|2025 MAP 1 re-do, 6a]], p292 | 1.5 | $2x_1 + 5x_2$; $2x_1 + 3x_2 \ge 6$, $x_1 - x_2 \le -1$ (section 8) | (d), unbounded: official key [EXAMS p289] |

*Sources: [EXAMS p216, p219, p231, p267, p273, p277, p280, p292]*

**Older papers: the LP relaxation at the root of a graphical branch-and-bound tree.** Solve just the relaxation; the branching comes in [[l10-branch-and-bound|Chapter 10]].

| Paper, question, pages | Objective; constraints | Relaxation optimum |
|---|---|---|
| 2012 1st partial, Q2.1, p3–4 | max $5x_1 + 4x_2$; $3x_1 + 4x_2 \le 11$ | $(\tfrac{11}{3}, 0)$, $z = \tfrac{55}{3}$ (official) |
| 2013 final, Q2.1, p19–20 | max $x_1 + 1.5x_2$; $2x_1 + x_2 \le 10$, $1.5x_1 + 3x_2 \le 20$ | $(\tfrac{20}{9}, \tfrac{50}{9}) \approx (2.22, 5.56)$, $z = \tfrac{95}{9} \approx 10.56$ (official) |
| 2013 1st partial, Q2.1, p34–35 | see [[l02-lp-models-and-graphical-method#Putting it together]] | $(\tfrac{19}{4}, \tfrac{41}{12})$, $z = \tfrac{245}{6}$ (official) |
| 2015 1st re-do, Q2.1, p75 | see the CPLEX check question in section 9 | $(2.8, 1.8)$, $z = 51.6$ (Claude, no official answer) |
| [[map1-redo-2025-11-05#Q7a\|2025 MAP 1 re-do, Q7]], p293 | see section 8 | $(\tfrac73, 0)$, $z = 7$, given in the paper's tree; the whole edge to $(\tfrac32, \tfrac54)$ ties |

*Sources: [EXAMS p3–4, p19–20, p34–35, p75, p293]*

The scanned papers of 2014–2020 hold ten more graphical branch-and-bound questions, most with handwritten answers. They belong to [[l10-branch-and-bound|Chapter 10]].

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. From a word problem to an LP | W12 p48, p50–51 · LPR p6–7, p26–27 |
| 2. Sets, indices and parameters | W34 p19–21 · LPR p7 |
| 3. The four assumptions | W12 p53 |
| 4. Forms and conversions | LPR p6–12 · W12 p58 |
| 5. Drawing a constraint | LPR p13, p28 · W12 p59 |
| 6. Listing the corners | LPR p29–30, p46 · W12 p55, p61 |
| 7. Sliding the objective line | LPR p31–32 · W12 p60, p63–64 |
| 8. No single best point | LPR p33, p46, p70–71, p92 |
| 9. CPLEX | W12 p54–55 · PROJ p1 |
| Skipped (see What to skip) | W12 p52, p60, p62 · LPR p14–23 |
