---
title: "Chapter 3 · The simplex method: why it works"
type: lecture
chapter: 3
sources: [LPR, W12, W34]
map: 1
tier: must
hours: 1.5
topics: []
tags: [lecture, linear-programming]
updated: 2026-11-29
---

> [!abstract] In this chapter
> You'll learn how the **simplex method** finds the best solution of a linear program: it walks from corner to better corner of the region of allowed solutions. This chapter builds the idea and runs it in plain algebra. [[l04-simplex-tableau|Chapter 4]] turns it into the tableau the exams use. Both are the foundation for MAP 1. Time: about 1.5 hours.

## Before you start

- **[[l02-lp-models-and-graphical-method|Chapter 2]], ideally.** It covers modelling and the graphical method in depth. If you skipped it, section 1 recaps what a linear program is, so you can start here.
- **Solving linear equations by elimination.** You did this in TMA4115. The simplex method is elimination plus a few rules for choosing which variable to eliminate.

## What you'll be able to do

- Say what a linear program is and name its parts.
- Explain why the best solution sits at a corner, and why comparing a corner with its neighbours is enough.
- Rewrite $\le$ constraints as equations with slack variables, and match each corner to a basic feasible solution.
- Do simplex steps by hand in dictionary form: choose the entering variable, find the leaving variable, rewrite.

## 1. What a linear program is

Here's the example the next two chapters use. EERT-GIF makes two models of medical implant. Each Model 1 needs 2 units of silicone, 1 hour on a high-tech machine and 1 hour of finishing on Robot 1. Each Model 2 needs 1 unit of silicone, 2 machine hours and 1 hour on Robot 2. Per day there are 18 units of silicone, 15 machine hours, 8 hours on Robot 1 and 6 hours on Robot 2. Model 1 earns 30 € of profit and Model 2 earns 40 €.

How many of each should EERT-GIF make per day? Let $x_1$ and $x_2$ be the number of Model 1 and Model 2 implants made per day. To keep the numbers small, measure profit $z$ in tens of euros, so Model 1 earns 3 and Model 2 earns 4. Then the question becomes:

$$
\begin{aligned}
\max\ z = {} & 3x_1 + 4x_2 \\
\text{subject to } & 2x_1 + x_2 \le 18 && \text{(silicone)}\\
& x_1 + 2x_2 \le 15 && \text{(machine hours)}\\
& x_1 \le 8 && \text{(Robot 1 hours)}\\
& x_2 \le 6 && \text{(Robot 2 hours)}\\
& x_1,\ x_2 \ge 0.
\end{aligned}
$$

This is a **linear program**, or LP: choose numbers to maximise (or minimise) a quantity, subject to limits. Its parts have names. The unknowns you choose, $x_1$ and $x_2$, are the **decision variables**. The quantity you maximise, $z = 3x_1 + 4x_2$, is the **objective function**.

The limits are the **constraints**: each says that some combination of the variables can't exceed (or fall below, or must equal) a fixed number. The last line, $x_1, x_2 \ge 0$, is a special constraint called non-negativity: you can't make a negative number of implants.

It's called *linear* because every term is a number times a single variable. There are no products like $x_1 x_2$, no squares and no square roots. That restriction is what makes the problem solvable by the clever method in this chapter.

> [!question]- Check yourself: could "$x_1 x_2 \le 10$" be a constraint in a linear program?
> No. It multiplies two variables together, so it isn't linear. ([[l08-modelling-tricks|Chapter 8]] shows tricks for rewriting some non-linear conditions as linear ones.)

**How the MAP asks this:** the 2025 MAP 1 re-do used linear or integer programs in four of its seven questions: a modelling question, the simplex start, and two branch-and-bound questions [EXAMS p290–294].

*Sources: [LPR p6–7, p26–27, p31], [W12 p48]*

## 2. The big idea: walk along the corners

With two variables you can draw the problem. Each constraint cuts the plane along a straight line and keeps one side. What's left after all the cuts is the **feasible region**: every production plan that respects all the constraints. Its **corners** are the points where two of its boundary lines meet.

![[lp-corners.svg]]
*The EERT-GIF feasible region with its six corners A–F and each corner's profit $z$. Hollow red points are crossings of two boundary lines outside the region; G is one of them, and two more, (0, 18) and (15, 0), are off the chart. The labels like "$x_3 = 0$" are explained in section 3. Redrawn from the LP review slides.*

### Why the best plan is at a corner

All plans with the same profit lie on a straight line. For example, every plan with $3x_1 + 4x_2 = 24$ lies on one line, and every plan with profit 33 lies on a parallel line further up and to the right. The figure below shows these as dashed lines. Raising the profit slides the line in the direction of the orange arrow.

![[simplex-path.svg]]
*The dashed lines are where profit equals 24, 33 and 37 (that is, 240, 330 and 370 €). The orange arrow shows the direction in which profit grows fastest. The black path A → B → C → D is the walk the simplex method takes, explained below. Redrawn from the LP review slides.*

So imagine sliding the profit line as far as you can while it still touches the region. The last point it touches is a corner, here D = (7, 4) with $z = 37$. That's why you only need to look at corners. (If the profit line happens to be parallel to an edge of the region, the whole edge touches at the end, so two corners tie. Chapter 4 shows how to spot that.)

Three facts follow, and the simplex method relies on all of them:

1. If the problem has a best solution at all, *at least one corner is optimal*. You never need to look inside the region.
2. A region like this has only *finitely many* corners. So a walk that keeps improving must end.
3. A corner that's at least as good as each of its **neighbouring corners** (the corners joined to it by an edge) is optimal overall. The region has no dents and the profit lines are straight, so there are no "local peaks" that could trap you.

The obvious way to use fact 1 is to list every corner and compare. Here that gives D, the best of the six. But the number of corners explodes as problems grow, so listing them all is hopeless for real models with hundreds of variables.

### Walking instead of listing

The simplex method uses fact 3 instead. It starts at one corner, usually the origin A, where nothing is produced. It moves along an edge to a neighbouring corner with a higher profit. When no neighbour is better, it stops, and fact 3 says it's done.

From A there are two edges: up the $x_2$-axis towards B, or along the $x_1$-axis towards F. Each Model 2 earns 4 and each Model 1 only 3, so the method starts by raising $x_2$ (section 5 gives the exact rule). It walks A → B → C → D, the black path in the figure above, and never visits E or F. The walk can only follow edges, so it goes up first and then along the top.

**What just happened.** You don't need every corner, only a chain of better and better neighbours. The rest of the chapter turns "move to a better neighbour" into arithmetic you can do without a picture.

> [!question]- Check yourself: why can the method stop at D without ever looking at F?
> D's two neighbouring corners are C ($z = 33$) and E ($z = 32$). Both are worse than D ($z = 37$), so by fact 3, D is optimal. F doesn't need to be checked at all.

**How the MAP asks this:** not directly. It's the reason the rules in section 5 and in Chapter 4 work.

*Sources: [LPR p23, p28–34, p44, p46], [W12 p61, p63–64]*

## 3. From inequalities to equations: slack variables

Algebra handles equations much better than inequalities, since you can solve equations by elimination. So the first step is to turn every $\le$ constraint into an equation. The trick is to give each constraint a variable that measures how much of its resource is left over.

Take the silicone constraint, $2x_1 + x_2 \le 18$. Whatever silicone the plan doesn't use is left over. Call that amount $x_3$:

$$2x_1 + x_2 + x_3 = 18, \qquad x_3 \ge 0.$$

This $x_3$ is a **slack variable**: it measures the unused part of a constraint's right-hand side. If the plan uses all the silicone, $x_3 = 0$. If it uses only 10 units, $x_3 = 8$. Slack can't be negative, because you can't use more silicone than you have.

Doing the same for all four constraints gives the slack form of the problem:

$$
\begin{aligned}
2x_1 + x_2 + x_3 &= 18 && x_3 = \text{unused silicone}\\
x_1 + 2x_2 + x_4 &= 15 && x_4 = \text{idle machine hours}\\
x_1 + x_5 &= 8 && x_5 = \text{idle Robot 1 hours}\\
x_2 + x_6 &= 6 && x_6 = \text{idle Robot 2 hours}
\end{aligned}
$$

with all six variables $\ge 0$. The objective doesn't change, because leftovers earn nothing: $z = 3x_1 + 4x_2 + 0x_3 + 0x_4 + 0x_5 + 0x_6$.

### Two names you'll meet in questions

A $\ge$ constraint works the other way round. For $x_1 + x_2 \ge 2$, you *subtract* a non-negative **surplus variable** $s$ that measures how far you are above the minimum: $x_1 + x_2 - s = 2$.

The course gives two tidy shapes an LP can be written in. The **inequality form** is a maximisation with only $\le$ constraints and non-negative variables, like EERT-GIF. The **standard form** has only equations and non-negative variables, like the slack form above. Textbooks don't all use these names the same way: the course textbook, Hillier & Lieberman, calls the inequality form "standard form" (Claude). So read exam wording carefully.

### Corners in the new language

Now comes the key connection. Each boundary line of the feasible region is exactly where one variable equals zero. The silicone line $2x_1 + x_2 = 18$ is where $x_3 = 0$, and the left axis is where $x_1 = 0$. That's what the labels in the first figure mean. A corner is where two boundary lines cross, so *at every corner, two of the six variables are zero.* The table shows which ones:

| Corner | $(x_1, x_2)$ | Zero variables | The other four |
|---|---|---|---|
| A | (0, 0) | $x_1, x_2$ | $x_3 = 18,\ x_4 = 15,\ x_5 = 8,\ x_6 = 6$ |
| B | (0, 6) | $x_1, x_6$ | $x_2 = 6,\ x_3 = 12,\ x_4 = 3,\ x_5 = 8$ |
| C | (3, 6) | $x_4, x_6$ | $x_1 = 3,\ x_2 = 6,\ x_3 = 6,\ x_5 = 5$ |
| D | (7, 4) | $x_3, x_4$ | $x_1 = 7,\ x_2 = 4,\ x_5 = 1,\ x_6 = 2$ |
| E | (8, 2) | $x_3, x_5$ | $x_1 = 8,\ x_2 = 2,\ x_4 = 3,\ x_6 = 4$ |
| F | (8, 0) | $x_2, x_5$ | $x_1 = 8,\ x_3 = 2,\ x_4 = 7,\ x_6 = 6$ |

**What just happened.** "Corner of the picture" now has an algebraic meaning: pick two variables, set them to zero, and solve the four equations for the other four. That's what you'll do instead of drawing.

> [!question]- Check yourself: what are the slack values at the point G = (8, 6)?
> Silicone: $x_3 = 18 - 2(8) - 6 = -4$. Machine: $x_4 = 15 - 8 - 2(6) = -5$. Robots: $x_5 = 0$ and $x_6 = 0$. Two slacks are negative, so G uses more silicone and machine time than exist. It's where two boundary lines cross, but it lies outside the region.

**How the MAP asks this:** setting up slack variables is the first step of every tableau question. The 2025 MAP 1 re-do also asked what you must do to an LP before the simplex method can start (see [[l04-simplex-tableau#Practice|Chapter 4's practice]]).

*Sources: [LPR p8–9, p12, p53, p84], [W34 p22]*

## 4. Basic solutions: corners in algebra

The table in section 3 gives you the vocabulary the rest of the course uses. In the slack form there are 4 equations and 6 variables. You pick 2 variables and set them to zero; these are the **nonbasic variables**. The other 4 are the **basic variables**. You find their values by solving the 4 equations. The set of basic variables is called the **basis**.

The result of that procedure is a **basic solution**. If all its values are $\ge 0$, it's a **basic feasible solution**. The important theorem is that basic feasible solutions are exactly the corners of the feasible region. So the rows of the table in section 3 are the six basic feasible solutions, and G is a basic solution that isn't feasible.

The general count works the same way. With $n$ decision variables and $m$ constraints (not counting non-negativity) you get $n + m$ variables after adding slacks. Each basic solution has $m$ basic variables and $n$ nonbasic ones. In the example, $n = 2$ and $m = 4$.

How many basic solutions can there be? There are 15 ways to choose 2 nonbasic variables out of 6. In this example (Claude's count), 2 of the 15 choices give no solution at all. Setting $x_1 = 0$ and $x_5 = 0$ asks the parallel lines $x_1 = 0$ and $x_1 = 8$ to cross, and the same happens with $x_2$ and $x_6$. Of the other 13 choices, 6 give corners and 7 give crossings outside the region, like G. The simplex method visits only corners, and only a few of them.

One more word you'll meet later. A basic solution is **degenerate** when one of its basic variables happens to equal zero. Geometrically, more boundary lines than usual pass through that corner (Claude). It's harmless but can confuse you the first time, so Chapter 4 works through an example.

> [!question]- Check yourself: is choosing $x_3$ and $x_6$ as the nonbasic variables a corner?
> $x_6 = 0$ gives $x_2 = 6$. Then $x_3 = 0$ gives $2x_1 + 6 = 18$, so $x_1 = 6$. Now the machine equation gives $x_4 = 15 - 6 - 12 = -3$, which is negative. So it's a basic solution but not feasible: the hollow point (6, 6) in the first figure.

**How the MAP asks this:** not directly, but you need these words for every later chapter that works with a tableau (the dual simplex, Gomory cuts).

*Sources: [LPR p29, p43–44, p69]*

## 5. Simplex steps, in plain algebra

Now the real question: how do you move from a corner to a *better* neighbour using only algebra? The clearest way to see it is a **dictionary**. A dictionary writes each basic variable on the left, expressed in terms of the nonbasic variables, with the objective $z$ on the last line.

At corner A, the nonbasic variables are $x_1$ and $x_2$. Rearranging the four equations gives the starting dictionary:

$$
\begin{aligned}
x_3 &= 18 - 2x_1 - x_2\\
x_4 &= 15 - x_1 - 2x_2\\
x_5 &= 8 - x_1\\
x_6 &= 6 - x_2\\
z &= 0 + 3x_1 + 4x_2
\end{aligned}
$$

Set the nonbasic variables to zero and read off the corner: $x_3 = 18$, $x_4 = 15$, $x_5 = 8$, $x_6 = 6$, and $z = 0$. That's corner A: produce nothing, and everything is left over.

### Step 1: which variable should start growing?

Look at the $z$ line: $z = 3x_1 + 4x_2$. Each unit of $x_1$ adds 3 to $z$, and each unit of $x_2$ adds 4. Raising either one would help, and either choice eventually reaches the optimum.

To make the method predictable, the course uses **Dantzig's rule**: pick the variable with the biggest gain per unit, here $x_2$. Exam answers assume this rule [EXAMS p27]. The chosen variable is the **entering variable**: it's about to join the basis. (Claude: had you picked $x_1$ instead, the walk would go A → F → E → D, also three moves.)

### Step 2: how far can it grow?

Keep $x_1 = 0$ and let $x_2$ grow. Every basic variable must stay $\ge 0$, so check each line:

- $x_3 = 18 - x_2 \ge 0$ means $x_2 \le 18$.
- $x_4 = 15 - 2x_2 \ge 0$ means $x_2 \le 7.5$.
- $x_5 = 8$ doesn't involve $x_2$, so it sets no limit.
- $x_6 = 6 - x_2 \ge 0$ means $x_2 \le 6$.

The tightest limit wins: $x_2$ can grow to 6, and at that point $x_6$ hits zero. So $x_6$ is the **leaving variable**: it drops out of the basis. Finding it by taking the smallest limit is the **ratio test**. In the picture, you're moving up the $x_2$-axis from A, and the first boundary you hit is the Robot 2 line $x_2 = 6$. That's corner B.

### Step 3: rewrite the dictionary for the new corner

Solve the $x_6$ line for the entering variable: $x_2 = 6 - x_6$. Then substitute that into every other line:

$$
\begin{aligned}
x_3 &= 18 - 2x_1 - (6 - x_6) = 12 - 2x_1 + x_6\\
x_4 &= 15 - x_1 - 2(6 - x_6) = 3 - x_1 + 2x_6\\
x_5 &= 8 - x_1\\
x_2 &= 6 - x_6\\
z &= 3x_1 + 4(6 - x_6) = 24 + 3x_1 - 4x_6
\end{aligned}
$$

The nonbasic variables are now $x_1$ and $x_6$. Setting them to zero gives corner B: $x_2 = 6$, $x_3 = 12$, $x_4 = 3$, $x_5 = 8$, and $z = 24$. This rewriting is called **pivoting**.

### Second move: from B to C

In the new $z$ line, $z = 24 + 3x_1 - 4x_6$, only $x_1$ has a positive coefficient, so $x_1$ enters. Raising $x_6$ would *lower* $z$ by 4 per unit: it means leaving Robot 2 idle and walking back towards A.

How far can $x_1$ grow, with $x_6$ kept at 0?

- $x_3 = 12 - 2x_1 \ge 0$ means $x_1 \le 6$.
- $x_4 = 3 - x_1 \ge 0$ means $x_1 \le 3$.
- $x_5 = 8 - x_1 \ge 0$ means $x_1 \le 8$.
- $x_2 = 6 - x_6$ doesn't involve $x_1$, so it sets no limit.

The tightest is 3, from $x_4$, so $x_4$ leaves. Solve its line for $x_1$, giving $x_1 = 3 - x_4 + 2x_6$, and substitute:

$$
\begin{aligned}
x_3 &= 12 - 2(3 - x_4 + 2x_6) + x_6 = 6 + 2x_4 - 3x_6\\
x_1 &= 3 - x_4 + 2x_6\\
x_5 &= 8 - (3 - x_4 + 2x_6) = 5 + x_4 - 2x_6\\
x_2 &= 6 - x_6\\
z &= 24 + 3(3 - x_4 + 2x_6) - 4x_6 = 33 - 3x_4 + 2x_6
\end{aligned}
$$

That's corner C: $x_1 = 3$, $x_2 = 6$, $z = 33$. The machine is now fully booked ($x_4 = 0$).

### Third move: from C to D

Now $x_6$ has a positive coefficient (+2), so it enters. In words: make one Model 2 fewer (that's one idle Robot 2 hour, $x_6 = 1$). You lose 4, but you free 2 machine hours, enough for 2 more Model 1 implants worth $2 \times 3 = 6$. The net gain is $+2$. How far can $x_6$ grow, with $x_4$ kept at 0?

- $x_3 = 6 - 3x_6 \ge 0$ means $x_6 \le 2$.
- $x_1 = 3 + 2x_6$ *grows* with $x_6$, so it can never hit zero. No limit.
- $x_5 = 5 - 2x_6 \ge 0$ means $x_6 \le 2.5$.
- $x_2 = 6 - x_6 \ge 0$ means $x_6 \le 6$.

Only lines where the entering variable has a minus sign can stop it. The tightest limit is 2, from $x_3$, so $x_3$ leaves. Solve its line for $x_6$, giving $x_6 = 2 - \tfrac13 x_3 + \tfrac23 x_4$, and substitute into the others:

$$
\begin{aligned}
x_6 &= 2 - \tfrac13 x_3 + \tfrac23 x_4\\
x_1 &= 3 - x_4 + 2\left(2 - \tfrac13 x_3 + \tfrac23 x_4\right) = 7 - \tfrac23 x_3 + \tfrac13 x_4\\
x_5 &= 5 + x_4 - 2\left(2 - \tfrac13 x_3 + \tfrac23 x_4\right) = 1 + \tfrac23 x_3 - \tfrac13 x_4\\
x_2 &= 6 - \left(2 - \tfrac13 x_3 + \tfrac23 x_4\right) = 4 + \tfrac13 x_3 - \tfrac23 x_4\\
z &= 33 - 3x_4 + 2\left(2 - \tfrac13 x_3 + \tfrac23 x_4\right) = 37 - \tfrac23 x_3 - \tfrac53 x_4
\end{aligned}
$$

### When to stop

Every coefficient in the $z$ line is now negative. Raising either nonbasic variable would lower the profit, so no neighbour is better, and you've reached the optimum: corner D, with $x_1 = 7$, $x_2 = 4$ and $z = 37$. Since profit was measured in tens of euros, that's 370 € per day.

**What just happened.** Each move has three parts. The entering variable is the one that raises $z$ fastest. The leaving variable is the first basic variable to hit zero. The pivot rewrites everything for the new corner. Three moves took you A → B → C → D, exactly the path in the second figure.

> [!question]- Check yourself: at corner B, the $z$ line is $z = 24 + 3x_1 - 4x_6$. Why not let $x_6$ enter?
> Its coefficient is $-4$, so each unit of $x_6$ lowers profit by 4. Raising $x_6$ means leaving Robot 2 idle, so you'd make fewer Model 2 implants. Only variables with a positive coefficient in the $z$ line are worth bringing in.

> [!question]- Check yourself: solve a small one in dictionary form
> Maximise $x_1 + 2x_2$ subject to $x_1 + x_2 \le 6$, $x_2 \le 3$, $x_1, x_2 \ge 0$, with slacks $x_3$ and $x_4$.
>
> *Answer:* Start with $x_3 = 6 - x_1 - x_2$, $x_4 = 3 - x_2$, $z = x_1 + 2x_2$. Then $x_2$ enters (gain 2). The limits are 6 from $x_3$ and 3 from $x_4$, so $x_4$ leaves: $x_2 = 3 - x_4$, $x_3 = 3 - x_1 + x_4$, $z = 6 + x_1 - 2x_4$. Next $x_1$ enters, and its only limit is 3, from $x_3$: $x_1 = 3 - x_3 + x_4$, $z = 9 - x_3 - x_4$. Every coefficient is negative, so the optimum is $x_1 = x_2 = 3$ with $z = 9$.

**How the MAP asks this:** the dictionary itself isn't examined. But every tableau question in Chapter 4 is this calculation in disguise, and when a tableau rule confuses you, translating back to a dictionary shows why it works.

*Sources: [LPR p52–58, p66–67, p71], [W12 p68]*

## Key takeaways

- A linear program maximises or minimises a linear objective subject to linear constraints. Its feasible region has finitely many corners.
- If there's a best solution, one sits at a corner. A corner at least as good as its neighbours is optimal, so you can walk from corner to better corner and stop when no neighbour is better.
- Slack variables turn $\le$ constraints into equations. At every corner, at least as many variables are zero as there are decision variables (more at a degenerate corner).
- Basic feasible solutions are corners: set the nonbasic variables to zero and solve for the basic ones.
- One simplex step: the variable with the biggest positive coefficient in the $z$ line enters (Dantzig's rule); the first basic variable to hit zero leaves (ratio test); then rewrite (pivot).
- You're at the optimum when every coefficient in the $z$ line is $\le 0$.

## Words to know

| Term | Meaning |
|---|---|
| simplex method | Algorithm that solves an LP by moving from corner to better neighbouring corner |
| linear program | A problem of maximising or minimising a linear objective subject to linear constraints (LP for short) |
| decision variables | The unknowns you choose ($x_1$, $x_2$) |
| objective function | The quantity to maximise or minimise ($z$) |
| constraints | The limits the variables must respect; non-negativity ($x \ge 0$) is one of them |
| feasible region | All solutions that satisfy every constraint |
| corners | Points where two boundary lines of the feasible region meet; the optimum is at one of them |
| neighbouring corners | Corners joined by an edge of the feasible region |
| slack variable | Non-negative variable added to a $\le$ constraint; it measures the unused amount |
| surplus variable | Non-negative variable subtracted from a $\ge$ constraint; it measures the amount above the minimum |
| inequality form | A maximisation with only $\le$ constraints and non-negative variables |
| standard form | An LP with only equations and non-negative variables (in the course's naming) |
| nonbasic variables | The variables set to zero to pick out a basic solution |
| basic variables | The variables solved for once the nonbasic ones are zero; there are as many as there are constraints |
| basis | The set of basic variables |
| basic solution | The solution you get by setting the nonbasic variables to zero and solving for the basic ones |
| basic feasible solution | A basic solution with every value $\ge 0$; it's a corner of the feasible region |
| degenerate | A basic solution in which some basic variable equals zero |
| dictionary | The basic variables and $z$ written in terms of the nonbasic variables |
| Dantzig's rule | Choose as entering variable the one with the biggest gain per unit (largest positive coefficient in the $z$ line) |
| entering variable | The nonbasic variable that joins the basis in a step |
| leaving variable | The basic variable that drops out (becomes zero) in a step |
| ratio test | Find how far the entering variable can grow before some basic variable hits zero; the tightest limit picks the leaving variable |
| pivoting | Rewriting the system so the entering variable becomes basic |

## What to skip

- **Convexity theory:** the formal definitions of convex sets, cones, faces and convex functions in the LP review. Keep only the consequences used in section 2: the optimum is at a corner, and a corner better than its neighbours is optimal.
- **The extreme-point and representation theorems.** They aren't asked in the papers checked so far.
- **The 3-D plots:** the objective-function plots in the Weeks 1–2 slides. The 2-D picture is all you need.

## Practice

- The two dictionary check questions in section 5.
- Then go on to [[l04-simplex-tableau|Chapter 4]], which runs the same example in a tableau and has the exam-style practice for both chapters.

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. What a linear program is | LPR p6–7, p26–27, p31 · W12 p48 |
| 2. The big idea | LPR p23, p28–34, p44, p46 · W12 p61, p63–64 |
| 3. Slack variables | LPR p8–9, p12, p53, p84 · W34 p22 |
| 4. Basic solutions | LPR p29, p43–44, p69 |
| 5. Simplex steps in algebra | LPR p52–58, p66–67, p71 · W12 p68 |
| Skipped (see What to skip) | LPR p14–22, p42, p45 · W12 p60, p62 |
