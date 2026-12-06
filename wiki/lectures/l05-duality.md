---
title: "Chapter 5 · Duality and shadow prices"
type: lecture
chapter: 5
sources: [LPR, W12, W34, EXR, LPSOL, EXAMS, PROJ]
map: 1
tier: must
hours: 2.5
topics: []
tags: [lecture, linear-programming]
updated: 2026-12-05
---

> [!abstract] In this chapter
> Every linear program has a twin, its dual. You'll learn to write it, why the twins share the same optimal value, how to get the dual's solution free from the primal's, and what those numbers mean to a manager. MAP 1 asked about duality in five of its eight papers from 2022 to 2025. Time: about 2.5 hours.

## Before you start

- **Chapter 4, section 3.** [[l04-simplex-tableau#3. Reading the final tableau|Reading a final tableau]]: binding constraints, scarce and abundant resources, shadow prices. This chapter explains where those numbers come from.
- **Slack variables.** See [[l03-simplex-method#3. From inequalities to equations: slack variables|Chapter 3, section 3]]. The running example is EERT-GIF again.
- **Solving two equations in two unknowns.** From TMA4115; it's all the algebra the dual needs.

## What you'll be able to do

- Write the dual of any linear program: max or min, any constraint type, variables of any sign.
- Use weak and strong duality to judge statements about primal and dual values.
- Find the optimal dual solution from the primal optimum with complementary slackness.
- Read the dual solution from an optimal simplex tableau.
- Explain shadow prices and reduced costs to a manager.

## 1. The dual, built from a story

Here is EERT-GIF's problem from Chapters 3 and 4 once more, with profit measured in tens of euros. Next to each constraint is a new symbol, $y_1$ to $y_4$. This section explains what they are.

$$
\begin{aligned}
\max\ z = {} & 3x_1 + 4x_2 \\
\text{subject to } & 2x_1 + x_2 \le 18 && (y_1)\ \text{silicone}\\
& x_1 + 2x_2 \le 15 && (y_2)\ \text{machine hours}\\
& x_1 \le 8 && (y_3)\ \text{Robot 1 hours}\\
& x_2 \le 6 && (y_4)\ \text{Robot 2 hours}\\
& x_1,\ x_2 \ge 0.
\end{aligned}
$$

Now change the point of view. An investor offers to rent all of EERT-GIF's resources for a day: the silicone, the machine hours and both robots' hours. The company's accountant must price each unit of each resource. What's the lowest total rent the company should accept? (The course tells this story about a cork company, CorkMaxPro; here it uses EERT-GIF's numbers.)

Call the prices $y_1$ (per unit of silicone), $y_2$ (per machine hour), $y_3$ (per Robot 1 hour) and $y_4$ (per Robot 2 hour). Renting out must be at least as good as producing. One Model 1 implant uses 2 units of silicone, 1 machine hour and 1 Robot 1 hour, and earns 3. If those resources rented for less than 3, the company would rather make the implant. So the prices must satisfy $2y_1 + y_2 + y_3 \ge 3$.

The same reasoning for Model 2 (1 unit of silicone, 2 machine hours, 1 Robot 2 hour, profit 4) gives $y_1 + 2y_2 + y_4 \ge 4$. Prices can't be negative. The total rent is $18y_1 + 15y_2 + 8y_3 + 6y_4$ (that's how much of each resource there is), and the investor wants to pay as little as possible. So the accountant's question is itself a linear program:

$$
\begin{aligned}
\min\ w = {} & 18y_1 + 15y_2 + 8y_3 + 6y_4 \\
\text{subject to } & 2y_1 + y_2 + y_3 \ge 3 && (x_1)\ \text{Model 1}\\
& y_1 + 2y_2 + y_4 \ge 4 && (x_2)\ \text{Model 2}\\
& y_1,\ y_2,\ y_3,\ y_4 \ge 0.
\end{aligned}
$$

This new problem is the **dual problem**, or simply the dual. The original problem, EERT-GIF's production plan, is the **primal problem**. Each price $y_i$ is a **dual variable**: there's one per primal constraint, written next to that constraint above.

### The dual as a mirror

Put all of the primal's numbers in one grid. Read across a row for a primal constraint, and down a column for a dual constraint.

| | $x_1$ | $x_2$ | right-hand side |
|---|---|---|---|
| silicone ($y_1$) | 2 | 1 | 18 |
| machine ($y_2$) | 1 | 2 | 15 |
| Robot 1 ($y_3$) | 1 | 0 | 8 |
| Robot 2 ($y_4$) | 0 | 1 | 6 |
| profit | 3 | 4 | |

The $x_1$ column, $(2, 1, 1, 0)$ with profit 3 at the bottom, is the dual constraint $2y_1 + y_2 + y_3 + 0y_4 \ge 3$. The right-hand-side column $(18, 15, 8, 6)$ becomes the dual's objective. The recipe, for a maximisation with only $\le$ constraints and non-negative variables:

1. One dual variable $y_i$ per primal constraint (here 4).
2. One dual constraint per primal variable (here 2).
3. Dual objective coefficients = primal right-hand sides.
4. Dual right-hand sides = primal objective coefficients.
5. Dual constraint $j$ takes its coefficients from column $j$ of the grid.
6. Max becomes min, every dual constraint is $\ge$, every $y_i \ge 0$. (Section 2 handles other shapes.)

In symbols, write $m$ for the number of constraints and $n$ for the number of variables. Write $a_{ij}$ for the coefficient of $x_j$ in constraint $i$, $b_i$ for the right-hand side of constraint $i$, and $c_j$ for the profit of $x_j$. Then the primal and its dual are:

$$
\max \sum_{j=1}^{n} c_j x_j \ \text{ s.t. } \sum_{j=1}^{n} a_{ij} x_j \le b_i \ \ (i = 1, \dots, m),\ \ x_j \ge 0
\qquad\longleftrightarrow\qquad
\min \sum_{i=1}^{m} b_i y_i \ \text{ s.t. } \sum_{i=1}^{m} a_{ij} y_i \ge c_j \ \ (j = 1, \dots, n),\ \ y_i \ge 0.
$$

In words: *minimise the total value of the resources, so that every product's resources are worth at least its profit.* With $A$ for the grid and $b$, $c$ as vectors, the pair is $\max\{c^\top x : Ax \le b,\ x \ge 0\}$ and $\min\{b^\top y : A^\top y \ge c,\ y \ge 0\}$. The transpose $A^\top$ is the mirror: rows become columns. Exam questions use this matrix notation.

### The dual's surplus variables

To turn the dual's $\ge$ constraints into equations, subtract a non-negative surplus variable, as in Chapter 3. The course numbers them after the dual variables, here $y_5$ and $y_6$:

$$2y_1 + y_2 + y_3 - y_5 = 3, \qquad y_1 + 2y_2 + y_4 - y_6 = 4.$$

These are the **dual surplus variables**: how far the rent of one product's resources exceeds its profit. Sections 5 and 6 use them.

> [!tip] Claude's take: story first
> The slides build the dual mechanically and tell the renting story at the end. Story first makes the $\ge$ signs and the "min" obvious.

**What just happened.** The dual is the same data read the other way round: rows become columns, right-hand sides become costs, max becomes min. The primal asks how to use the resources; the dual asks what they're worth. The common slip: each dual constraint comes from a *column* (one product), never from a row.

> [!question]- Check yourself: write the dual of exercise R1(c)
> Maximise $x_1 + 10x_2$ subject to $2x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 3$, $x_1, x_2 \ge 0$.
>
> *Answer:* two constraints give two dual variables, and two primal variables give two dual constraints, from the columns $(2, 1)$ and $(1, 2)$:
>
> $$\min\ w = 4y_1 + 3y_2 \quad \text{s.t. } 2y_1 + y_2 \ge 1,\quad y_1 + 2y_2 \ge 10,\quad y_1, y_2 \ge 0.$$
>
> The official solution names them $\pi_1, \pi_2$.

**How the MAP asks this:** writing the dual is the second step of every part of exercise R1, and it underlies the MAP duality questions of sections 3 to 6 (five of the eight MAP 1 papers from 2022 to 2025) [EXAMS p227, p239, p244, p264, p279].

*Sources: [LPR p79–81, p84–85, p97, p101–102], [W12 p69–70], [W34 p19–21, p29–30], [LPSOL p8]*

## 2. Duals of any linear program

EERT-GIF had the tidiest shape: a maximisation with only $\le$ constraints and non-negative variables. Exam questions also have minimisations, $\ge$ and $=$ constraints, and variables that may be negative. One table covers them all.

A variable with no sign restriction, allowed to take any real value, is called a **free variable**. Each row of the table pairs a constraint on one side with its partner variable on the other.

| In the max problem | In the min problem |
|---|---|
| a $\le$ constraint | its variable is $\ge 0$ |
| a $\ge$ constraint | its variable is $\le 0$ |
| an $=$ constraint | its variable is free |
| a variable $\ge 0$ | its constraint is $\ge$ |
| a variable $\le 0$ | its constraint is $\le$ |
| a free variable | its constraint is $=$ |

If the primal is a max, find its constraints and variables on the left and read the dual's partners on the right. If it's a min, go from right to left. This works because the dual of the dual is the primal (section 3).

> [!tip] Claude's take: natural, odd, free
> A shortcut. In a max problem the *natural* constraint is $\le$ (a resource limit); in a min problem it's $\ge$ (a requirement). The natural variable is $\ge 0$. Natural pairs with natural, odd with odd ($\le 0$, or the odd direction), and an equality with a free variable. Some textbooks call this the "sensible, odd, bizarre" rule.

Why these signs? (Claude's argument.) A $\ge$ row in a max problem is a natural $\le$ row times $-1$, so its dual variable flips sign: $\le 0$. An $=$ row is a $\le$ row and a $\ge$ row at once; their two dual variables (one $\ge 0$, one $\le 0$) always appear added together, and the sum can be anything: free.

### Worked example: a minimisation

Exercise R1(e) is a minimisation with one constraint in each direction:

$$\min\ z = 3x_1 + 5x_2 \quad \text{s.t. } 2x_1 + 3x_2 \le 6\ \ (\pi_1),\quad x_1 + x_2 \ge 2\ \ (\pi_2),\quad x_1, x_2 \ge 0.$$

The official solutions call the dual variables $\pi_i$ instead of $y_i$. The primal is a min, so look everything up in the right column:

1. The dual is a max. Its objective uses the right-hand sides: $6\pi_1 + 2\pi_2$.
2. Constraint 1 is $\le$. In the right column, "a $\le$ constraint" sits next to "a variable $\le 0$", so $\pi_1 \le 0$.
3. Constraint 2 is $\ge$. It sits next to "a variable $\ge 0$", so $\pi_2 \ge 0$.
4. Both primal variables are $\ge 0$. "Its variable is $\ge 0$" sits next to "a $\le$ constraint", so both dual constraints are $\le$. Their coefficients are the columns $(2, 1)$ and $(3, 1)$, and their right-hand sides are the costs 3 and 5.

$$\max\ w = 6\pi_1 + 2\pi_2 \quad \text{s.t. } 2\pi_1 + \pi_2 \le 3,\quad 3\pi_1 + \pi_2 \le 5,\quad \pi_1 \le 0,\ \ \pi_2 \ge 0.$$

This is exactly the official answer. The shortcut agrees: in a min, $\ge$ is natural (so $\pi_2 \ge 0$) and $\le$ is odd (so $\pi_1 \le 0$).

**What just happened.** One table, read in the right direction, handles every shape of problem. The usual mistake is applying the max-problem rules to a min, where it's the $\ge$ constraints that get non-negative dual variables.

> [!question]- Check yourself: write the dual of exercise R1(b)
> Minimise $-3x_1 + x_2$ subject to $16x_1 - 4x_2 \le 13$, $-3x_1 - 2x_2 \le -8$, $x_1, x_2 \ge 0$.
>
> *Answer:* both constraints are $\le$ in a min problem, which is odd, so both dual variables are $\le 0$. Both $x$'s are $\ge 0$, so both dual constraints are $\le$:
>
> $$\max\ w = 13\pi_1 - 8\pi_2 \quad \text{s.t. } 16\pi_1 - 3\pi_2 \le -3,\quad -4\pi_1 - 2\pi_2 \le 1,\quad \pi_1, \pi_2 \le 0.$$
>
> This matches the official handwritten solution.

> [!question]- Check yourself: the general case (Exercise 7 of the exercise set)
> A maximisation of $\sum_j c_j x_j$ with $x_j \ge 0$ has three blocks of constraints $\sum_j a_{ij} x_j \ ? \ b_i$: rows $1$ to $m'$ are $\le$, rows $m'+1$ to $m''$ are $\ge$, and rows $m''+1$ to $m'''$ are $=$. What's its dual?
>
> *Claude-written answer:* minimise $\sum_{i=1}^{m'''} b_i y_i$ subject to $\sum_{i=1}^{m'''} a_{ij} y_i \ge c_j$ for every $j$, with $y_i \ge 0$ for $i \le m'$, $y_i \le 0$ for $m' < i \le m''$, and $y_i$ free for $m'' < i \le m'''$. The dual constraints stay $\ge$ because every $x_j \ge 0$.

**How the MAP asks this:** two older papers asked for the primal and dual models of a small invented transportation problem (December 2019) or assignment problem (January 2020), for 4 points [EXAMS p169], [EXAMS p181]. Chapter 14 covers those.

*Sources: [LPR p83, p87, p93], [W12 p100], [LPSOL p4–5, p13–14]*

## 3. Weak and strong duality

EERT-GIF maximises profit, and the accountant minimises rent. How are their values related? Look at a few feasible solutions of each, side by side.

![[duality-bounds.svg]]
*Blue: four production plans (corners from Chapter 3) and their profits $z$. Red: four dual-feasible price vectors $y$ and their rents $w$. Claude's figure, EERT-GIF numbers.*

Every production plan earns at most 37, and every rent offer is worth at least 37. The two sets never cross; they touch at one number.

That's no accident. **Weak duality** says: for a max primal, any feasible primal solution $x$ and any feasible dual solution $y$ satisfy $z(x) \le w(y)$. Every feasible rent offer is an upper bound on every plan's profit.

### Why weak duality holds

Take plan C, $x = (3, 6)$, with profit 33, and the rent offer $y = (0, 0, 3, 4)$, worth 48. Two steps get you from 33 to 48.

First, each product earns at most the rent of the resources it uses (the dual constraints): $3 \le 2y_1 + y_2 + y_3$ and $4 \le y_1 + 2y_2 + y_4$. Multiply each by its (non-negative) production amount and add:

$$z = 3x_1 + 4x_2 \le (2y_1 + y_2 + y_3)\,x_1 + (y_1 + 2y_2 + y_4)\,x_2 = 3 \cdot 3 + 4 \cdot 6 = 33.$$

Second, regroup that total by resource: $y_1(2x_1 + x_2) + y_2(x_1 + 2x_2) + y_3 x_1 + y_4 x_2 = 0 + 0 + 3 \cdot 3 + 4 \cdot 6 = 33$. Each resource's use is at most what's available (the primal constraints), and prices are $\ge 0$, so the total is at most $18y_1 + 15y_2 + 8y_3 + 6y_4 = 48$.

The same two steps work for any feasible pair (Claude's proof; the course gives none):

$$z = \sum_j c_j x_j \ \le\ \sum_j \Big(\sum_i a_{ij} y_i\Big) x_j \ =\ \sum_i y_i \Big(\sum_j a_{ij} x_j\Big) \ \le\ \sum_i b_i y_i = w.$$

The first $\le$ uses dual feasibility and $x \ge 0$; the second uses primal feasibility and $y \ge 0$.

### When the two values meet

Plan D, $x = (7, 4)$, earns 37. The rent offer $y = (\tfrac23, \tfrac53, 0, 0)$ is feasible ($2 \cdot \tfrac23 + \tfrac53 = 3$ and $\tfrac23 + 2 \cdot \tfrac53 = 4$), and it's worth $18 \cdot \tfrac23 + 15 \cdot \tfrac53 = 12 + 25 = 37$. No plan can beat 37, a rent offer's value, and no offer can go below 37, a plan's profit. So both are optimal.

The course states this as **strong duality**: if a feasible $x^*$ and a feasible $y^*$ have equal objective values, both are optimal. A second theorem (section 4) adds that whenever the primal has an optimum, so does the dual, with the same value. The lowest acceptable rent equals the best profit: 37, or 370 €.

### The dual of the dual, and minimisation primals

The accountant's problem is a min with natural $\ge$ constraints and $y \ge 0$, so by section 2 its dual is a max with $\le$ constraints and $x \ge 0$: the data mirror back to EERT-GIF's problem. The dual of the dual is the primal. "Primal" and "dual" are just labels for two views of one situation, the CEO's and the accountant's.

So a min primal plays the accountant's role, and the inequality turns around. The safe rule: the max problem's value never exceeds the min problem's, whichever you call the primal.

**What just happened.** Any feasible solution of one problem bounds the other, and at the optimum the bounds meet. A common slip is to think the values are always equal: only optimal values are.

> [!question]- Check yourself: bound the optimum without solving
> Plan F, $x = (8, 0)$, earns 24. The price vector $y = (1, 1, 0, 2)$ is offered. What can you say about EERT-GIF's optimal profit?
>
> *Answer:* first check that $y$ is dual feasible: $2 \cdot 1 + 1 + 0 = 3 \ge 3$ and $1 + 2 \cdot 1 + 2 = 5 \ge 4$, and all prices are $\ge 0$. Its value is $18 + 15 + 0 + 12 = 45$. So $24 \le z^* \le 45$: the optimal profit lies between 240 € and 450 €.

**How the MAP asks this:** two past multiple-choice questions.

> [!question] Past MAP: October 2023, MAP 1, question II.1 (2 points)
> A linear program minimises $c^\top x$, and its dual maximises $b^\top y$. Which statements are correct? (More than one may be.) (a) $c^\top x^* = b^\top y^*$ when $x^*$ and $y^*$ are optimal. (b) $c^\top x = b^\top y$ for every feasible $x$ and $y$. (c) $c^\top x \ge b^\top y$ for every feasible $x$ and $y$. (d) $c^\top x \le b^\top y$ for every feasible $x$ and $y$.

> [!success]- Official answer
>
> *Source: [EXAMS p239]*
>
> **Answer: (a) and (c).** *Why (Claude):* (a) is strong duality. (c) is weak duality for a min primal: the min side is never below the max side. (b) is false: feasible solutions usually leave a gap (24 and 45 above). (d) has the inequality the wrong way round.

> [!question] Past MAP: November 2023, MAP 1 re-do, question II.1 (2 points)
> Which statements about linear programming duality are correct? (a) The primal and the dual model the same problem. (b) The primal and the dual can have different optimal values. (c) The dual of a minimisation problem is a minimisation problem. (d) The dual of the dual is the primal.

> [!success]- Official answer
>
> *Source: [EXAMS p244]*
>
> **Answer: (a) and (d).** *Why (Claude):* (a) they are the CEO's and the accountant's views of one situation. (b) is false by strong duality. (c) is false: the dual of a min is a max. (d) is the result you just saw.

*Sources: [LPR p86–88, p103], [W12 p71–72], [W34 p31]*

## 4. The four possible outcomes

Chapter 4 showed that a linear program can also be unbounded or infeasible. What does the dual do then? Exactly one of four things is true:

| Primal | Dual |
|---|---|
| has an optimal solution | has an optimal solution, with the same value |
| unbounded | infeasible |
| infeasible | unbounded |
| infeasible | infeasible |

Weak duality explains the middle rows: one feasible dual solution would cap the primal's objective, so an unbounded primal can't have one. The same works the other way round.

A check with Chapter 4's tiny unbounded example: maximise $x_1 + x_2$ subject to $x_1 - x_2 \le 1$ and $x_1, x_2 \ge 0$. One constraint gives one dual variable $y \ge 0$, and the columns $(1)$ and $(-1)$ give:

$$\min\ w = y \quad \text{s.t. } y \ge 1,\quad -y \ge 1,\quad y \ge 0.$$

The second constraint says $y \le -1$, contradicting the first. So the dual is infeasible, as the table predicts.

The last row really happens (Claude's example). Maximise $x_1$ subject to $x_1 - x_2 \le -1$ and $-x_1 + x_2 \le -1$: adding them gives $0 \le -2$. The dual's constraints $y_1 - y_2 \ge 1$ and $-y_1 + y_2 \ge 0$ add up to $0 \ge 1$. Both are infeasible.

**What just happened.** The pair always lands in one of these four rows; one side is never optimal while the other isn't. The trap: an infeasible dual doesn't prove the primal is unbounded, because both can be infeasible.

> [!question]- Check yourself: a feasible primal with an infeasible dual
> A maximisation has a feasible solution with $z = 50$, and its dual turns out to be infeasible. What can you conclude?
>
> *Answer:* a feasible primal rules out rows 3 and 4, and an infeasible dual rules out row 1. That leaves row 2: the primal is unbounded.

**How the MAP asks this:**

> [!question] Past MAP: October 2025, MAP 1, question 4 (2 points)
> The primal is a maximisation linear program. Which statements are correct? (a) The primal's optimal value equals the dual's optimal value. (b) The primal's optimal value is smaller than the dual's. (c) The dual of the dual is a maximisation problem. (d) If the primal is feasible, the dual is infeasible.

> [!success]- Official answer
>
> *Source: the answer table on the cover [EXAMS p277]; the question is on [EXAMS p279]*
>
> **Answer: (a) and (c).** *Why (Claude):* (a) is strong duality, taking for granted that an optimum exists. (b) contradicts strong duality. (c) holds because the dual of the dual is the primal, which is a max. (d) is false: EERT-GIF and its dual are both feasible.

*Sources: [LPR p92]*

## 5. Complementary slackness: the dual solution for free

Exercise R1 asks for the optimal dual solution without solving the dual. Can you get it from the primal optimum? Yes, with one more idea.

Go back to section 3. Plan C, $x = (3, 6)$, earned 33, and the offer $y = (0, 0, 3, 4)$ was worth 48: a gap of 15. Where from? The offer pays 3 per Robot 1 hour, but plan C leaves 5 Robot 1 hours idle. Paying for idle time is the whole gap: $3 \times 5 = 15$.

That's true in general (Claude's derivation). Write $s_i$ for the slack of primal constraint $i$, and $r_j$ for the surplus of dual constraint $j$. Substitute $b_i = \sum_j a_{ij} x_j + s_i$ into $w$ and $c_j = \sum_i a_{ij} y_i - r_j$ into $z$, and the double sums cancel:

$$w - z = \sum_i y_i\, s_i + \sum_j x_j\, r_j.$$

Every term is a product of two non-negative numbers: $y_i s_i$ is the price paid for resource $i$'s idle units, and $x_j r_j$ is product $j$'s over-pricing times the amount made. At plan C the slacks are $(6, 0, 5, 0)$ and both dual surpluses are 0, so the gap is $3 \times 5 = 15$.

At an optimal pair the gap is zero, by strong duality, and a sum of non-negative terms is zero only if every term is zero. That's **complementary slackness**: at an optimal pair, $y_i s_i = 0$ for every constraint and $x_j r_j = 0$ for every variable. In words:

- If a primal constraint has slack, its dual variable is 0. (So a positive dual value means a binding constraint.)
- If a primal variable is positive, its dual constraint holds with equality. (So a dual constraint with surplus means that variable is 0.)

The course states it as a theorem: a feasible $x^*$ and a feasible $y^*$ are optimal *if and only if* both conditions hold. In vector form: $x^{*\top} r^* = 0$ and $y^{*\top} s^* = 0$.

### The method

1. Solve the primal (graphically or by simplex) to get $x^*$ and $z^*$.
2. Plug $x^*$ into each primal constraint. Every constraint with slack gets $y_i = 0$.
3. For every $x_j^* > 0$, write dual constraint $j$ as an equation.
4. Solve these equations for the remaining dual variables.
5. Check that $y$ is dual feasible (its signs and every dual constraint) and that $w = z^*$.

### Worked example: EERT-GIF

1. From Chapter 4: $x^* = (7, 4)$ and $z^* = 37$.
2. Slacks at $x^*$: silicone $18 - (14 + 4) = 0$, machine $15 - (7 + 8) = 0$, Robot 1 $8 - 7 = 1$, Robot 2 $6 - 4 = 2$. Robot 1 and Robot 2 have slack, so $y_3 = 0$ and $y_4 = 0$.
3. Both $x_1 = 7$ and $x_2 = 4$ are positive, so both dual constraints are equations: $2y_1 + y_2 + y_3 = 3$ and $y_1 + 2y_2 + y_4 = 4$.
4. With $y_3 = y_4 = 0$: $2y_1 + y_2 = 3$ and $y_1 + 2y_2 = 4$. Double the second, $2y_1 + 4y_2 = 8$, and subtract the first: $3y_2 = 5$, so $y_2 = \tfrac53$. Then $y_1 = 4 - \tfrac{10}{3} = \tfrac23$.
5. All $y_i \ge 0$, and $w = 18 \cdot \tfrac23 + 15 \cdot \tfrac53 + 0 + 0 = 12 + 25 = 37 = z^*$. ✓

So $y^* = (\tfrac23, \tfrac53, 0, 0)$: the same numbers as the shadow prices in Chapter 4. Section 6 shows why.

**What just happened.** Primal slack forces zeros in the dual, and positive primal variables force dual equations, usually just enough to pin down $y$. The rules run one way only: a binding constraint can still have a zero price (section 6 has one), and $x_j = 0$ forces nothing.

> [!question]- Check yourself: the slides' own example
> Minimise $6x_1 + 3x_2$ subject to $x_1 \ge 1$, $x_1 + x_2 \ge 2$, $x_1, x_2 \ge 0$. The optimum is $x^* = (1, 1)$ with $z^* = 9$. Write the dual, and find its solution with complementary slackness.
>
> *Answer:* a min with natural $\ge$ constraints gives a max with $y \ge 0$, and $x \ge 0$ gives $\le$ dual constraints. The columns are $(1, 1)$ and $(0, 1)$:
>
> $$\max\ w = y_1 + 2y_2 \quad \text{s.t. } y_1 + y_2 \le 6,\quad y_2 \le 3,\quad y_1, y_2 \ge 0.$$
>
> Both primal constraints are binding at $(1, 1)$, so no $y$ is forced to 0. Both $x$'s are positive, so both dual constraints are equations: $y_2 = 3$ and $y_1 = 6 - 3 = 3$. Check: $w = 3 + 2 \cdot 3 = 9 = z^*$. ✓

> [!question]- Check yourself: exercise R1(e)
> The primal (section 2) has optimum $x^* = (2, 0)$ with $z^* = 6$. Find the dual solution.
>
> *Answer:* constraint 1 gives $2 \cdot 2 + 3 \cdot 0 = 4 < 6$, so it has slack and $\pi_1 = 0$. $x_1 = 2 > 0$, so $2\pi_1 + \pi_2 = 3$, which gives $\pi_2 = 3$. Check: the signs $\pi_1 = 0 \le 0$ and $\pi_2 = 3 \ge 0$ are allowed, and $3\pi_1 + \pi_2 = 3 \le 5$ holds (with room to spare, which is fine because $x_2 = 0$). Finally $w = 6 \cdot 0 + 2 \cdot 3 = 6 = z^*$. ✓ This is the official answer.

**How the MAP asks this:**

> [!question] Past MAP: November 2022, MAP 1 re-do, question II.1 (1.5 points)
> What can the complementary slackness conditions of linear programming be used for? (a) Checking whether a feasible primal solution $x$ and a feasible dual solution $y$ are optimal. (b) Checking whether an optimal $x$ and an optimal $y$ are feasible. (c) Checking whether a problem has any feasible solution. (d) Checking whether a problem is unbounded.

> [!success]- Official answer
>
> *Source: [EXAMS p227]*
>
> **Answer: (a).** *Why (Claude):* that's the theorem: a feasible pair is optimal exactly when complementary slackness holds. (b) is backwards: optimal solutions are feasible by definition. (c) and (d) are wrong because the conditions need a feasible pair in hand; whether one exists is section 4's question.

*Sources: [LPR p91, p103], [W12 p73, p78–79], [W34 p31], [EXR p1], [LPSOL p13–15]*

## 6. Reading the dual solution from the optimal tableau

If you solved the primal by simplex, there's an even faster route: the dual solution is already in the final tableau. Here is EERT-GIF's, from Chapter 4.

| $c_B$ | Basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $\hat b_i$ |
|---|---|---|---|---|---|---|---|---|
| 0 | $x_6$ | 0 | 0 | 1/3 | −2/3 | 0 | 1 | 2 |
| 3 | $x_1$ | 1 | 0 | 2/3 | −1/3 | 0 | 0 | 7 |
| 0 | $x_5$ | 0 | 0 | −2/3 | 1/3 | 1 | 0 | 1 |
| 4 | $x_2$ | 0 | 1 | −1/3 | 2/3 | 0 | 0 | 4 |
| | $z_j$ | 3 | 4 | **2/3** | **5/3** | **0** | **0** | |
| | $z_j - c_j$ | 0 | 0 | 2/3 | 5/3 | 0 | 0 | 37 |

Under the slack columns $x_3$ to $x_6$, the $z_j$ row reads $\tfrac23, \tfrac53, 0, 0$ (in bold): these are $y_1$ to $y_4$, in the order of the slacks. Slacks have $c_j = 0$, so the $z_j - c_j$ row shows the same numbers. Under $x_1, x_2$, the reduced costs $0, 0$ are the dual surpluses $y_5, y_6$, and the bottom-right 37 is $w^*$. In general, for a maximisation with $\le$ constraints:

| In the optimal primal tableau | In the dual |
|---|---|
| $z_j - c_j$ under the slack of constraint $i$ | the dual variable $y_i$ (the shadow price of constraint $i$) |
| $z_j - c_j$ under the decision variable $x_j$ | the surplus of dual constraint $j$ |
| the bottom-right value $z$ | the optimal dual value $w^*$ |

> [!tip] Claude's take: why the dual is in the bottom row
> Pivoting only ever adds multiples of constraint rows to the bottom row. So the final bottom row is the starting one, $(-3, -4, 0, 0, 0, 0 \mid 0)$, plus some multiple of each original constraint row. Under slack $i$'s column only row $i$ started with a 1, so the final entry there *is* row $i$'s multiplier. Check: $(-3, -4, 0, 0, 0, 0 \mid 0) + \tfrac23 (2, 1, 1, 0, 0, 0 \mid 18) + \tfrac53 (1, 2, 0, 1, 0, 0 \mid 15) = (0, 0, \tfrac23, \tfrac53, 0, 0 \mid 37)$.

### Worked example: Exercise 8 of the exercise set

Find the optimal dual solution of Exercise 6 (Chapter 4's "Putting it together") and check complementary slackness. Exercise 6 maximises $x_1 + x_2 + x_3$ subject to $x_1 + x_2 + x_3 \le 4$, $x_1 \le 2$, $x_3 \le 3$ and $3x_2 + x_3 \le 6$, with slacks $x_4$ to $x_7$. Its optimal tableau has $x^* = (2, 2, 0)$ and the bottom row $(0, 0, 0, 1, 0, 0, 0 \mid 4)$.

> [!note]- Claude-written solution (verified 2026-12-05 with an exact-fraction script)
> **Read the dual.** Under the slacks $x_4, x_5, x_6, x_7$ the bottom row shows $1, 0, 0, 0$. So $y^* = (1, 0, 0, 0)$ and $w^* = 4 = z^*$.
>
> **Write the dual and check it.** One variable per constraint, one constraint per $x_j$ (the columns are $(1, 1, 0, 0)$, $(1, 0, 0, 3)$ and $(1, 0, 1, 1)$):
>
> $$\min\ w = 4y_1 + 2y_2 + 3y_3 + 6y_4 \quad \text{s.t. } y_1 + y_2 \ge 1,\quad y_1 + 3y_4 \ge 1,\quad y_1 + y_3 + y_4 \ge 1,\quad y \ge 0.$$
>
> With $y = (1, 0, 0, 0)$ the three left sides are $1, 1, 1$, so $y$ is feasible, and $w = 4$. ✓
>
> **Complementary slackness.** At $x^* = (2, 2, 0)$ the four slacks are $4 - 4 = 0$, $2 - 2 = 0$, $3 - 0 = 3$ and $6 - 6 = 0$. Only constraint 3 has slack, and indeed $y_3 = 0$. Both $x_1$ and $x_2$ are positive, so dual constraints 1 and 2 must hold with equality, and they do ($1 = 1$). Every product $y_i s_i$ and $x_j r_j$ is zero. ✓
>
> **Notice constraint 4.** It's binding, yet its dual value is 0. That's Chapter 4's degenerate corner ($x_7 = 0$ in the basis): "binding" doesn't force a positive price.

> [!warning] Signs in other tableaus
> This reading is for a maximisation whose $\le$ rows got slacks. In a minimisation, or after a row was multiplied by $-1$ (as in [[l06-dual-simplex-and-reoptimisation|Chapter 6]]), a sign can flip. The slides' dual simplex example (section 5's first check question) ends with $-3, -3$ under the slacks, but the dual values are $+3, +3$. Safe habit (Claude): size from the tableau, sign from section 2's table, then check $w = z$.

**What just happened.** The final tableau holds both solutions: the primal one in the $\hat b_i$ column, the dual one in the bottom row under the slacks. Don't look for dual values in the $\hat b_i$ column.

> [!question]- Check yourself: read a dual from Chapter 4's practice tableau
> Exercise R1(d) maximises $2x_1 + x_2$ subject to $x_1 + 4x_2 \le 6$ and $3x_1 + 4x_2 \le 10$. Its optimal tableau (Chapter 4, section 6) has the bottom row $(0, \tfrac53, 0, \tfrac23 \mid \tfrac{20}{3})$ under $x_1, x_2, x_3, x_4$. What's the dual solution?
>
> *Answer:* under the slacks $x_3, x_4$: $y^* = (0, \tfrac23)$, with $w^* = \tfrac{20}{3}$. Check: $6 \cdot 0 + 10 \cdot \tfrac23 = \tfrac{20}{3}$. ✓ This matches the official answer ($\pi_1 = 0$, $\pi_2 = \tfrac23$). Section 7 explains the $\tfrac53$ under $x_2$.

**How the MAP asks this:**

> [!question] Past MAP: November 2024, MAP 1 re-do, question II.1 (2 points)
> You have the optimal tableau of a primal linear program. Which statements are correct? (a) The dual solution can't be read directly from the tableau. (b) The values of the dual variables are in the $\bar c_j$ row. (c) The values of the non-zero dual variables are in the $\hat b_i$ column. (d) In this situation the dual problem may be infeasible.

> [!success]- Official answer
>
> *Source: [EXAMS p264]*
>
> **Answer: (b).** *Why (Claude):* under the slack columns, the $\bar c_j = z_j - c_j$ row holds the dual values, so (a) is wrong too. (c) is wrong: the $\hat b_i$ column holds the primal basic values. (d) is wrong: an optimal primal means the dual has an optimal solution too (section 4).

*Sources: [LPR p80, p82], [W12 p99, p101], [LPSOL p10–12]*

## 7. What the numbers mean: shadow prices and reduced costs

A manager asks "should we buy more silicone?" and "why don't we make product 2?". The dual answers both.

### Shadow prices

[[l04-simplex-tableau#3. Reading the final tableau|Chapter 4, section 3]] showed that one extra unit of silicone raises EERT-GIF's profit by $\tfrac23$ (about 6.67 €), and one extra machine hour by $\tfrac53$ (about 16.67 €). The **shadow price** of a constraint is exactly that: the change in the optimal objective per unit increase of its right-hand side. The course also calls it the dual variable, marginal value or marginal valuation: all names for the optimal $y_i$.

The robots' shadow prices are 0: abundant resources are always worth 0, since the company already has some spare. That's complementary slackness in economic clothes.

Read the other way round, a shadow price is an **opportunity cost**: losing one machine hour costs 16.67 € of profit. So 16.67 € is the most worth paying for an extra hour, and the least worth accepting for giving one up.

> [!warning] Shadow prices hold for small changes only
> A shadow price is valid only while the same corner stays optimal; add enough silicone and another constraint binds. The course assumes a unique, non-degenerate optimum and doesn't teach how far a change can go. (Claude: put the change into the final dictionary as Chapter 4 did, and check that every basic variable stays $\ge 0$. For silicone, $\tfrac23$ holds from 12 to 19.5 units.)

### Reduced costs: what it takes to make a product

For a product you don't make, the reduced cost $z_j - c_j$ says how much its profit per unit must rise before making it pays. Why? Value the resources that one unit of product $j$ uses at the shadow prices. That total, $\sum_i a_{ij} y_i$, is the product's **imputed cost**. The reduced cost is imputed cost minus profit.

Take exercise R1(d) again. The optimum makes no $x_2$; the shadow prices are $(0, \tfrac23)$. One unit of $x_2$ uses 4 units of each resource, so its imputed cost is $4 \cdot 0 + 4 \cdot \tfrac23 = \tfrac83$. It earns only 1, so its reduced cost is $\tfrac83 - 1 = \tfrac53$: the number in the final tableau. Product 2's profit must rise above $\tfrac83$ before it's worth making. (At exactly $\tfrac83$ it ties, and there are multiple optima; Claude.)

The course closes the renting story with three remarks: the minimum rent equals the best profit (strong duality); abundant resources are worth 0; and a product whose imputed cost exceeds its revenue isn't made. The last two are complementary slackness.

**What just happened.** Shadow prices value the resources; reduced costs compare each product's profit with the value of what it uses. Both sit in the bottom row. Watch the sign: a positive reduced cost on a product you don't make is a profit *shortfall*, not a gain.

> [!question]- Check yourself: two management questions
> (1) EERT-GIF could rent one extra Robot 1 hour for 1 €. Is it worth it? (2) A supplier problem means one unit of silicone less per day. What does that cost?
>
> *Answer:* (1) No. Robot 1 already has an idle hour, so its shadow price is 0. (2) Silicone's shadow price is $\tfrac23$, so about 6.67 € of daily profit. *Claude's check:* with 17 units, the optimum is $x = (\tfrac{19}{3}, \tfrac{13}{3})$ with $z = \tfrac{109}{3} = 37 - \tfrac23$.

**How the MAP asks this:** no paper checked asks for this interpretation in words; the MAPs test it through tableau reading (section 6). For the project report's sensitivity analysis [PROJ p2], shadow prices are the first tool for a pure LP, but don't carry over directly to integer models (Claude).

*Sources: [LPR p99–100, p103–104], [W34 p18, p22–27, p31–32]*

## Putting it together: exercise R1(a)

Exercise R1(a) chains everything in this chapter; the official handwritten solution follows these steps. Try it on paper first.

$$\max\ z = 3x_1 + 2x_2 \quad \text{s.t. } 2x_1 + 5x_2 \le 25,\quad 5x_1 + 2x_2 \le 25,\quad x_1 + x_2 \le 7,\quad x_1, x_2 \ge 0.$$

Tasks: (1) solve it graphically; (2) write the dual; (3) find the optimal dual solution and value without solving the dual; (4) say which resource is abundant, and what one more unit of each scarce resource is worth.

> [!success]- Official answer, worked out
>
> *Source: [LPSOL p1–3]*
>
> **(1) Solve.** The feasible region has five corners. Their profits are $(0, 0)$: 0, $(5, 0)$: 15, $(\tfrac{11}{3}, \tfrac{10}{3})$: $\tfrac{53}{3}$, $(\tfrac{10}{3}, \tfrac{11}{3})$: $\tfrac{52}{3}$, and $(0, 5)$: 10. The best is where constraints 2 and 3 cross. From $x_2 = 7 - x_1$, constraint 2 gives $5x_1 + 14 - 2x_1 = 25$, so $x_1 = \tfrac{11}{3}$ and $x_2 = \tfrac{10}{3}$, with $z^* = 11 + \tfrac{20}{3} = \tfrac{53}{3}$.
>
> ![[r1a-region.svg]]
>
> *The feasible region of R1(a), its corners, and the profit line through the optimum. Redrawn from the official handwritten solution.*
>
> **(2) The dual.** A max with $\le$ constraints and $x \ge 0$, so a min with $\ge$ constraints and $y \ge 0$. The columns are $(2, 5, 1)$ and $(5, 2, 1)$:
>
> $$\min\ w = 25y_1 + 25y_2 + 7y_3 \quad \text{s.t. } 2y_1 + 5y_2 + y_3 \ge 3,\quad 5y_1 + 2y_2 + y_3 \ge 2,\quad y_1, y_2, y_3 \ge 0.$$
>
> **(3) Complementary slackness.** Constraint 1: $2 \cdot \tfrac{11}{3} + 5 \cdot \tfrac{10}{3} = \tfrac{72}{3} = 24 < 25$, so it has slack 1 and $y_1 = 0$. Constraints 2 and 3 are binding ($25 = 25$, $7 = 7$). Both $x$'s are positive, so both dual constraints are equations; with $y_1 = 0$ they read $5y_2 + y_3 = 3$ and $2y_2 + y_3 = 2$. Subtracting gives $3y_2 = 1$, so $y_2 = \tfrac13$, and then $y_3 = 2 - \tfrac23 = \tfrac43$.
>
> **Check.** All $y_i \ge 0$, and $w = 25 \cdot 0 + 25 \cdot \tfrac13 + 7 \cdot \tfrac43 = \tfrac{25}{3} + \tfrac{28}{3} = \tfrac{53}{3} = z^*$. So $y^* = (0, \tfrac13, \tfrac43)$ is optimal, by strong duality.
>
> **(4) Interpret (Claude).** Resource 1 is abundant (one unit spare), so it's worth 0. One more unit of resource 2 raises the optimum by about $\tfrac13$, and one more unit of resource 3 by about $\tfrac43$.

*Sources: [EXR p1], [LPSOL p1–3]*

## Key takeaways

- Every linear program has a dual: one variable per primal constraint, one constraint per primal variable, right-hand sides and objective swapped, max turned into min.
- Signs follow one table: natural constraints give variables $\ge 0$ ($\le$ in a max, $\ge$ in a min), odd ones give $\le 0$, equalities give free variables. The dual of the dual is the primal.
- Weak duality: for any feasible pair, the max problem's value never exceeds the min problem's. Strong duality: equal values prove optimality, and optimal values are equal (textbooks often keep the name for this second part).
- Exactly one of four cases holds: both optimal (equal values), one unbounded and the other infeasible, or both infeasible.
- Complementary slackness: a constraint with slack has dual value 0; a positive variable has a binding dual constraint. It gives the dual solution from the primal optimum.
- In an optimal max tableau with $\le$ constraints, the dual values are the $z_j - c_j$ entries under the slacks, and $w^*$ is the bottom-right $z$.
- A dual value is a shadow price: the profit from one more unit of a resource (0 if abundant). Reduced cost = imputed cost − profit.

## Words to know

| Term | Meaning |
|---|---|
| dual problem | The linear program built from the primal's data read column by column; for a resource problem, it prices the resources |
| primal problem | The original linear program, as opposed to its dual |
| dual variable | One variable per primal constraint; at the optimum it equals that constraint's shadow price |
| dual surplus variables | The surplus variables of the dual's $\ge$ constraints ($y_5$, $y_6$ for EERT-GIF); they equal the primal reduced costs of the decision variables |
| free variable | A variable with no sign restriction; it pairs with an equality constraint |
| weak duality | For any feasible pair, the max problem's value is at most the min problem's value |
| strong duality | Equal values for a feasible pair prove both optimal; and when an optimum exists, the primal and dual optimal values are equal |
| complementary slackness | At an optimal pair, every (slack × dual variable) and every (primal variable × dual surplus) is zero |
| shadow price | Change in the optimal objective per unit increase of a constraint's right-hand side; also called dual variable or marginal value |
| opportunity cost | The profit lost by giving up one unit of a resource; equal to its shadow price |
| imputed cost | The value of the resources one unit of a product uses, priced at the shadow prices |

## What to skip

- **Farkas' lemma and its picture.** A tool for proving strong duality; no paper checked asks for it.
- **Lagrangian duality:** saddle points and the Lagrangian dual. Not asked in the papers checked.
- **The general optimal tableau in symbols.** It uses $\hat a_{ij}$ and positions $(i)$; reading the numbers, as in section 6, is enough.
- **The formal primal-dual pairs with slack vectors.** Section 5's $s_i$ and $r_j$ carry the content.

## Practice

- **Exercise R1, parts (a)–(e):** for each part, write the dual and find the dual solution with complementary slackness [EXR p1]. Part (a) is worked in [[l05-duality#Putting it together exercise R1(a)|Putting it together]]; the other parts appear in the check questions.

> [!success]- Official answers to R1, for checking
>
> *Source: [LPSOL p1–15]*
>
> | Part | Primal optimum | Dual optimum |
> |---|---|---|
> | (a) max | $x^* = (\tfrac{11}{3}, \tfrac{10}{3})$, $z^* = \tfrac{53}{3}$ | $y^* = (0, \tfrac13, \tfrac43)$, $w^* = \tfrac{53}{3}$ |
> | (b) min | $x^* = (\tfrac{29}{22}, \tfrac{89}{44})$, $z^* = -\tfrac{85}{44}$ | $\pi^* = (-\tfrac{9}{44}, -\tfrac{1}{11})$, $w^* = -\tfrac{85}{44}$ |
> | (c) max | $x^* = (0, \tfrac32)$, $z^* = 15$ | $\pi^* = (0, 5)$, $w^* = 15$ |
> | (d) max | $x^* = (\tfrac{10}{3}, 0)$, $z^* = \tfrac{20}{3}$ | $\pi^* = (0, \tfrac23)$, $w^* = \tfrac{20}{3}$ |
> | (e) min | $x^* = (2, 0)$, $z^* = 6$ | $\pi^* = (0, 3)$, $w^* = 6$ |
>
> Claude: in (c), the handwritten solution justifies $\pi_1 + 2\pi_2 = 10$ by "$x_2^* = 0$". It should say $x_2^* \neq 0$ ($x_2^* = \tfrac32$): a *positive* variable forces the equation. The final answer is right.

- **Exercises 7 and 8:** from the Weeks 1–2 set, the general dual (section 2) and Exercise 6's dual solution (section 6).
- **The slides' dual simplex follow-up questions:** section 5's first check question.
- **Past MAP multiple choice (official answers on this page):** [[l05-duality#3. Weak and strong duality|section 3]] ([[map1-2023-10-11#II.1|October 2023 II.1]], [[map1-redo-2023-11-06#II.1|November 2023 re-do II.1]]), [[l05-duality#4. The four possible outcomes|section 4]] ([[map1-2025-10-03#Q4|October 2025 Q4]]), [[l05-duality#5. Complementary slackness the dual solution for free|section 5]] ([[map1-redo-2022-11-14#II.1|November 2022 re-do II.1]]), [[l05-duality#6. Reading the dual solution from the optimal tableau|section 6]] ([[map1-redo-2024-11-06#II.1|November 2024 re-do II.1]]).
- **Older open questions:** the transportation and assignment duals of section 2's MAP line [EXAMS p169], [EXAMS p181]. Try them after Chapter 14.

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. The dual, built from a story | LPR p78–81, p84–85, p97, p101–102 · W12 p69–70 · W34 p19–21, p29–30 |
| 2. Duals of any linear program | LPR p83, p87, p93 · W12 p100 · LPSOL p4–5, p13–14 |
| 3. Weak and strong duality | LPR p86–88, p103 · W12 p71–72 · W34 p31 |
| 4. The four possible outcomes | LPR p92 |
| 5. Complementary slackness | LPR p91, p103 · W12 p73, p78–79 · W34 p31 · EXR p1 |
| 6. Reading the dual from the tableau | LPR p80, p82 · W12 p99, p101 |
| 7. Shadow prices and reduced costs | LPR p99–100, p103–104 · W34 p18, p22–27, p31–32 |
| Putting it together | EXR p1 · LPSOL p1–3 |
| Skipped (see What to skip) | LPR p86 (P′, D′), p89–90, p98, p105–108 · W34 p25 |
