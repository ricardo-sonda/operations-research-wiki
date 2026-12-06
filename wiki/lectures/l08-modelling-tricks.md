---
title: "Chapter 8 · Modelling tricks: logic, big-M and linearisation"
type: lecture
chapter: 8
sources: [W34, W56, EXAMS]
map: 1
tier: must
hours: 3
topics: []
tags: [lecture, integer-programming, modelling]
updated: 2026-12-05
---

> [!abstract] In this chapter
> Real rules say "if", "or", "both" and "the largest of", but a MILP may only contain linear constraints. This chapter rewrites each such rule with binary variables and linear constraints. Every MAP 1 since 2022 has two to four questions built on these tricks, worth 3.5 to 7.5 of its 20 points. MAP 1. Time: about 3 hours.

## Before you start

- **[[l07-building-milp-models|Chapter 7]]:** the linking constraints of [[l07-building-milp-models#4. Location: open sites, then serve customers|section 4]] and [[l07-building-milp-models#5. Planning over time: lot-sizing|section 5]], and the big-M rows of [[l07-building-milp-models#7. One machine, many jobs: scheduling|section 7]]. This chapter turns them into general tools.
- **[[l01-how-or-works#3. The three parts of every model|Chapter 1, section 3]]:** binary variables, which can only be 0 or 1 and model yes/no decisions.

## What you'll be able to do

- Turn a rule between yes/no decisions ("at most $k$", "if A then B or C", "take $k$ if you take $i$ and $j$") into a linear constraint.
- Linearise a product of two, three or $n$ binary variables, or just the half of it a question asks for.
- Write an integer variable, a list of allowed values or a union of intervals with binary variables.
- Switch a constraint on and off with big-M, model "either … or …", and choose a valid value for M.
- Linearise "the largest of", "the smallest of" and absolute values, and recognise the rarer tricks.

## 1. Rules between yes/no decisions

You met Peterson & Johnson in Chapter 7's practice: five projects with profits 1, 1.8, 1.6, 0.8 and 1.4 (million dollars) that need 6, 12, 10, 4 and 8 of a budget of 20. Let $x_j = 1$ if project $j$ is chosen. Now the owners add three rules: choose at most three projects; choose P4 and P5 together or not at all; and if P1 is chosen, P3 must be too.

To **linearise** a condition means to rewrite it as linear constraints, often with extra variables. Here no extra variables are needed. Think of each $x_j$ as a switch. A rule only forbids some on/off combinations, and one linear inequality can cut off exactly those:

| Rule | Constraint | Combinations it forbids |
|---|---|---|
| At most three projects | $x_1 + x_2 + x_3 + x_4 + x_5 \le 3$ | any four or five switches on |
| P4 and P5 together or not at all | $x_4 = x_5$ | $(x_4, x_5) = (1, 0)$ and $(0, 1)$ |
| If P1, then P3 | $x_1 \le x_3$ | $x_1 = 1$ with $x_3 = 0$ |

Read the last row with both values of $x_1$. If $x_1 = 1$, it says $x_3 \ge 1$, so $x_3 = 1$. If $x_1 = 0$, it says $x_3 \ge 0$, which always holds. So it forbids exactly "P1 without P3".

*Claude's check:* 17 of the 32 subsets fit the budget, and the rules leave five: none, {P2}, {P3}, {P1, P3} and {P4, P5}. The best is {P1, P3}, profit 2.6, down from 3.4 without the rules. The first rule never bites, since any four projects cost at least $6 + 4 + 8 + 10 = 28$.

### A recipe for any rule: conjunctive normal form

Easy rules you can guess, but harder ones need a recipe, and the course gives one from logic. A **literal** is a statement that one binary variable can model, such as "P1 is chosen" ($x_1 = 1$) or its negation, "P1 is not chosen". Write the negation with $\lnot$.

A **clause** is a list of literals joined by OR ($\lor$), such as $x_3 \lor \lnot x_4 \lor x_5$. A clause is true when at least one of its literals is true.

A statement in **conjunctive normal form** (CNF) is a list of clauses joined by AND ($\land$). Every clause becomes one inequality: count $x$ for a literal and $1 - x$ for a negated one, and require the total to be at least 1. For example, $x_3 \lor \lnot x_4 \lor x_5$ becomes $x_3 + (1 - x_4) + x_5 \ge 1$. Each term is 1 exactly when its literal is true, so "total $\ge 1$" means "some literal is true".

Every statement built with $\land, \lor, \lnot, \Rightarrow$ and $\Leftrightarrow$ can be brought into CNF with these rules:

| | Rule | In words |
|---|---|---|
| i | $L_1 \land (L_2 \lor L_3) \equiv (L_1 \land L_2) \lor (L_1 \land L_3)$ | AND distributes over OR |
| ii | $L_1 \lor (L_2 \land L_3) \equiv (L_1 \lor L_2) \land (L_1 \lor L_3)$ | OR distributes over AND (the one that makes clauses) |
| iii | $\lnot(L_1 \land L_2) \equiv \lnot L_1 \lor \lnot L_2$ | "not both" = "one of them is false" |
| iv | $\lnot(L_1 \lor L_2) \equiv \lnot L_1 \land \lnot L_2$ | "neither" = "both false" |
| v | $L_1 \Rightarrow L_2 \equiv \lnot L_1 \lor L_2$ | an implication fails only if $L_1$ is true and $L_2$ false |
| vi | $L_1 \Leftrightarrow L_2 \equiv (L_1 \Rightarrow L_2) \land (L_2 \Rightarrow L_1)$ | "if and only if" is two implications |

The recipe:

1. Write the rule with $\land, \lor, \lnot, \Rightarrow$.
2. Remove $\Rightarrow$ and $\Leftrightarrow$ with rules v and vi, push each $\lnot$ inwards with iii and iv, and use ii until you have an AND of clauses.
3. Write one "total $\ge 1$" inequality per clause, then tidy it up.

### Worked example: the October 2025 MAP 1, question 3

*If $y_1 = 1$, then at least one of $y_2, y_3$ must equal 1.*

1. As logic: $y_1 \Rightarrow (y_2 \lor y_3)$.
2. Rule v: $\lnot y_1 \lor y_2 \lor y_3$. That's already one clause.
3. As an inequality: $(1 - y_1) + y_2 + y_3 \ge 1$. Subtract 1 from both sides and move $y_1$ across: $y_1 \le y_2 + y_3$.

That's the official answer. Check it against all eight combinations: only $y_1 = 1, y_2 = y_3 = 0$ breaks $y_1 \le y_2 + y_3$, and that's exactly what the rule forbids.

The same inequalities model the satisfiability problem from [[l07-building-milp-models#9. The rest of the catalogue|Chapter 7's catalogue]]. Add one variable $\alpha \ge 0$ to every clause's left side and minimise $\alpha$: the formula can be made true exactly when the optimum is $\alpha = 0$.

Here are the ready-made rules the papers keep asking, for binaries $x_1, \dots, x_n$:

| Rule | Constraint |
|---|---|
| at most / at least / exactly $k$ of them | $\sum_j x_j \le k$ / $\ge k$ / $= k$ |
| not both $i$ and $j$ | $x_i + x_j \le 1$ |
| if $i$ then $j$ | $x_i \le x_j$ |
| $i$ if and only if $j$ | $x_i = x_j$ |
| if $i$ then $j$ or $k$ | $x_i \le x_j + x_k$ |
| if $i$ and $j$ then $k$ | $x_i + x_j \le x_k + 1$ |
| if site $j$ is open, at least one of its neighbours $N(j)$ is | $y_j \le \sum_{l \in N(j)} y_l$ for every $j$ |

**What just happened.** A rule between yes/no decisions only forbids some switch combinations. Write it in CNF, and each clause becomes one "total $\ge 1$" inequality. The usual slip is $x_i + x_j \le x_k$ for "if $i$ and $j$ then $k$": it also forbids taking $i$ alone.

> [!question] Exam-style question (November 2022 MAP 1 re-do, question 4, 2 points)
> A knapsack has $n$ items. Which constraint says "item $k$ must be taken if both item $i$ and item $j$ are taken"? (a) $x_i + x_j \le x_k$; (b) $x_i + x_j \le x_k + 1$; (c) $x_i + x_j + x_k \le 1$; (d) $1 \le x_i + x_j + x_k$.

> [!success]- Official answer
>
> *Source: [EXAMS p226]*
>
> **Answer: (b).** *Why (Claude):* $(x_i \land x_j) \Rightarrow x_k$ becomes $\lnot x_i \lor \lnot x_j \lor x_k$ by rules v and iii, so $(1 - x_i) + (1 - x_j) + x_k \ge 1$, which is (b). Option (a) forbids taking $i$ alone, (c) forbids taking all three, and (d) forbids taking nothing.

> [!question]- Check yourself: two more Peterson & Johnson rules
> Write (1) "P2 and P3 can't both be chosen" and (2) "if P2 isn't chosen, P5 must be".
>
> *Answer:* (1) $x_2 + x_3 \le 1$. (2) $\lnot x_2 \Rightarrow x_5$ is $x_2 \lor x_5$ by rule v (two negations cancel), so $x_2 + x_5 \ge 1$.

**How the MAP asks this:** six of the eight MAP 1s since 2022 have such an item; the other two ask section 2's half products. Write-it questions asked for "exactly $k$" ($\sum_j x_j = k$, October 2024), the rule above (October 2025) and the neighbour rule in the table (November 2025 re-do).

Multiple-choice ones asked for "at most $k$" (October 2022 and November 2023, answer $\sum_j x_j \le k$), what the satisfiability problem is for (October 2024: whether some assignment makes the CNF true) and which CNF rules are correct (October 2022: rules vi and iv; $L_1 \Rightarrow L_2 \equiv L_1 \lor \lnot L_2$ was the trap).

*Sources: [W34 p45–47, p82–84], [EXAMS p214, p243, p258, p279, p289–290]*

## 2. Products of binary variables

Back to Peterson & Johnson, without section 1's rules. Suppose P4 and P5 together earn 3, not $0.8 + 1.4 = 2.2$. So the objective gains $3 - 2.2 = 0.8$ whenever both are chosen, which you can write as $+\,0.8\,x_4 x_5$. That product of two variables isn't linear.

The fix is an **auxiliary variable**: a new variable added only to model a condition. Let $z$ stand for "both are chosen", that is, $z \Leftrightarrow (x_4 \land x_5)$, and let section 1's recipe find the constraints:

- Rule vi: $(z \Rightarrow x_4 \land x_5) \land (x_4 \land x_5 \Rightarrow z)$.
- Rules v and iii: $(\lnot z \lor (x_4 \land x_5)) \land (\lnot x_4 \lor \lnot x_5 \lor z)$.
- Rule ii: $(\lnot z \lor x_4) \land (\lnot z \lor x_5) \land (\lnot x_4 \lor \lnot x_5 \lor z)$. Three clauses.
- One inequality each: $(1 - z) + x_4 \ge 1$, $(1 - z) + x_5 \ge 1$ and $(1 - x_4) + (1 - x_5) + z \ge 1$.

Tidied up, that's the product rule:

$$z \le x_4, \qquad z \le x_5, \qquad z \ge x_4 + x_5 - 1, \qquad z \ge 0.$$

This derivation is the official answer to a 2022 exam question. Check that it pins $z$ down in all four cases:

| $x_4$ | $x_5$ | $z \le x_4$ | $z \le x_5$ | $z \ge x_4 + x_5 - 1$ | so $z$ is |
|---|---|---|---|---|---|
| 0 | 0 | $z \le 0$ | $z \le 0$ | $z \ge -1$ | 0 (with $z \ge 0$) |
| 0 | 1 | $z \le 0$ | $z \le 1$ | $z \ge 0$ | 0 |
| 1 | 0 | $z \le 1$ | $z \le 0$ | $z \ge 0$ | 0 |
| 1 | 1 | $z \le 1$ | $z \le 1$ | $z \ge 1$ | 1 |

In every row $z = x_4 x_5$. So $z$ can be declared binary, or continuous with $z \ge 0$: the first row shows why $z \ge 0$ is needed then.

### Worked example: the interaction effect

The model becomes: maximise $x_1 + 1.8x_2 + 1.6x_3 + 0.8x_4 + 1.4x_5 + 0.8z$ subject to $6x_1 + 12x_2 + 10x_3 + 4x_4 + 8x_5 \le 20$, the three product constraints and all variables binary. *Claude's check, over the 17 subsets that fit the budget:* the best is {P1, P4, P5}, costing $6 + 4 + 8 = 18$ and earning $1 + 0.8 + 1.4 + 0.8 = 4.0$. Without the bonus, the best was {P1, P3, P4} at 3.4.

> [!tip] Claude's take: let the objective do half the work
> Here $z$ earns $+0.8$ in a maximisation, so it *wants* to be 1, and only $z \le x_4$ and $z \le x_5$ matter. For a cost in a minimisation, only $z \ge x_4 + x_5 - 1$ and $z \ge 0$ would. The official answers write all of them anyway, so do the same.

### Three or more binaries

The same reasoning works for any number of factors. For $w = xyz$: $w \le x$, $w \le y$, $w \le z$ and $w \ge x + y + z - 2$, with $w \ge 0$. For $n$ binaries, $z = \prod_j x_j$ needs

$$z \le x_j \ \ (j = 1, \dots, n), \qquad z \ge \sum_{j=1}^{n} x_j - (n - 1), \qquad z \ge 0.$$

Why $n - 1$? The sum reaches $n$ only when every factor is 1, and then the bound is $n - (n - 1) = 1$, so $z = 1$. If any factor is 0, the bound is at most 0, and $z \le x_j = 0$ does the rest. The official answer to a 2018 question also gives a shorter version for a binary $z$: one row $z \le \frac{1}{n}\sum_j x_j$ instead of the $n$ upper bounds, since the average is 1 only when every factor is 1.

### Half a product

The MAPs often ask for only one direction. Each answer is one or two of the product rule's inequalities:

| The question says | Constraint | Which part of the product rule |
|---|---|---|
| $z$ must be 1 if $x = y = 1$ | $x + y \le z + 1$ | $z \ge x + y - 1$ |
| $z$ must be 0 if $x = y = 0$ | $z \le x + y$ | (the clause $\lnot z \lor x \lor y$) |
| $z$ must be 0 if $x = 0$ or $y = 0$ | $z \le x$, $z \le y$ | the two upper bounds |
| the same, with $z$ an integer from 0 to $n$ | $z \le nx$, $z \le ny$ | the upper bounds, scaled by $n$ |

### A binary times a continuous variable

Now let $x$ be binary and $y$ continuous with known bounds $L \le y \le U$. The official 2013 answer replaces $z = xy$ by

$$Lx \le z \le Ux, \qquad y - U(1 - x) \le z \le y - L(1 - x).$$

If $x = 0$, the first pair gives $0 \le z \le 0$, and the second pair ($y - U \le 0 \le y - L$) holds automatically. If $x = 1$, the second pair gives $y \le z \le y$, so $z = y$. Either way $z = xy$. Section 8 uses this for fractions.

**What just happened.** A product of binaries is an AND, and an AND is three CNF clauses: $z \le$ each factor, and $z \ge$ (sum of factors) $- (n - 1)$. Half-product questions want just one side. The common slip is flipping the signs, which makes every combination with a zero infeasible.

> [!question] Exam-style question (October 2023 MAP 1, question 2, 1.5 points)
> Consider the product of $n$ binaries $\prod_{j=1}^{n} x_j$. (a) Let $z = \prod_j x_j$ be binary, with $z \ge x_j$ for every $j$ and $z \ge \sum_j x_j - (n - 1)$. (b) Let $z$ be binary, with $z \le x_j$ for every $j$ and $z \le \sum_j x_j - (n - 1)$. (c) A product of $n$ binaries can't be linearised. (d) None of these; justify.

> [!success]- Official answer
>
> *Source: [EXAMS p238]*
>
> **Answer: (d).** The written justification: $z \le x_j$ for every $j$ and $z \ge \sum_j x_j - (n - 1)$. *Why (Claude):* (a) forces $z = 1$ as soon as any factor is 1. (b) needs $z \le -1$ when two or more factors are 0, so those combinations become infeasible, and it lets $z = 0$ when all factors are 1. (c) is false, as the rule shows.

> [!question]- Check yourself: the November 2025 MAP 1 re-do, question 2
> Which linearises $w = xyz$? (a) $w \ge x, w \ge y, w \ge z$, $2 + w \le x + y + z$, $w$ free; (b) $w \le x, w \le y, w \le z$, $2 + w \ge x + y + z$, $w$ free; (c) as (a) with $w \in \{0, 1\}$; (d) as (b) with $w \in \{0, 1\}$.
>
> *Official answer:* (d), from the answer table on the paper's cover. *Why (Claude):* its last constraint is $w \ge x + y + z - 2$, the product rule. (a) and (c) flip every sign: with $x = y = z = 0$ they need $2 + w \le 0$ and $w \ge 0$, so no solution with a zero factor exists. (b) has the right inequalities but a free $w$: with $x = y = z = 0$, any $w$ from $-2$ to 0 fits. The 2022 re-do asked the same thing and accepted both "$w$ binary" and "$w \ge 0$".
>
> *Source: [EXAMS p289, p291]*

**How the MAP asks this:** in six MAP 1 items since 2022: $xyz$ (November 2022 and 2025 re-dos), $n$ binaries (October 2023), and the half products "$z = 0$ if $x = y = 0$" (October 2023, answer $z \le x + y$), "$z = 1$ if $x = y = 1$" (November 2023, answer $x + y \le z + 1$) and "$z = 0$ if $x = 0$ or $y = 0$, $z \le n$ integer" (November 2024, answer $z \le nx$, $z \le ny$). Older papers asked for $xy$ with $y$ continuous (2013, 2014 and 2019).

*Sources: [W34 p47–48, p50], [EXAMS p33, p150, p206, p225, p243, p263, p291]*

## 3. Integer and discrete values from binaries

Sometimes a variable may only take a few values. A warehouse comes in sizes 2, 3, 4 or 7. A machine runs at a speed in $[0, 2]$ or in $[4, 7.5]$, but never in between. Neither is a range, so no pair of bounds $l \le x \le u$ can say it. And sometimes you want an integer variable written with binaries only.

The idea is the same each time: give each allowed value (or each building block) its own binary switch, and write $x$ as a linear combination of the switches. Four patterns cover every question so far:

| You want | Write | With |
|---|---|---|
| an integer $0 \le x \le u$, compactly | $x = \sum_{i=1}^{k} 2^{i-1} y_i$ and $\sum_{i=1}^{k} 2^{i-1} y_i \le u$ | $k = \lceil \log_2(u + 1) \rceil$ binaries |
| an integer $0 \le x \le u$, one switch per value | $x = \sum_{i=0}^{u} i\,y_i$ and $\sum_{i=0}^{u} y_i = 1$ | $u + 1$ binaries |
| one of the values $v_1, \dots, v_k$ | $x = \sum_{i=1}^{k} v_i y_i$ and $\sum_{i=1}^{k} y_i = 1$ | $k$ binaries |
| $x$ in $[l_1, u_1]$ or in $[l_2, u_2]$ | $l_1(1 - y) + l_2 y \le x \le u_1(1 - y) + u_2 y$ | one binary: $y = 1$ picks the second interval |

The first row is the **binary expansion**: $x$ written in base 2, with $y_i$ as its bits. For $u = 5$ you need $k = \lceil \log_2 6 \rceil = 3$ bits, worth 1, 2 and 4. Each integer from 0 to 7 has exactly one bit pattern; for example, $5 = 1 + 4$ is $y_1 = 1, y_2 = 0, y_3 = 1$. The cap $y_1 + 2y_2 + 4y_3 \le 5$ removes 6 and 7. When $u + 1$ is a power of 2 the cap is redundant: $x = y_1 + 2y_2$ is exactly $\{0, 1, 2, 3\}$.

### Worked example: the November 2023 MAP 1 re-do, question 3

*Which defines an integer $x \in \{2, 3, 4, 7\}$ with binaries?* (a) $x = 2 + y_1 + 2y_2 + 5y_3$ with $y_1 + y_2 + y_3 \le 1$; (b) $x = 2y_1 + 3y_2 + 4y_3 + 7y_4$; (c) $x \le 2y_1 + 3y_2 + 4y_3 + 7y_4 + M(1 - y_1 - y_2 - y_3 - y_4)$ with $y_1 + y_2 + y_3 + y_4 = 1$; (d) none of these.

List the values each option allows:

- (a) All switches off gives 2; one switch on gives 3, 4 or 7. Exactly the set. ✓
- (b) Nothing stops several switches at once, so it allows 0, 5 ($= 2 + 3$), 16 and more. ✗
- (c) The constraint only bounds $x$ from above, so $x = 0$ is allowed too. ✗

The official answer is (a). It's the third table row shifted by the smallest value: $x = 2 + (3 - 2)y_1 + (4 - 2)y_2 + (7 - 2)y_3$, with "$\le 1$" because "all off" now means $x = 2$.

**What just happened.** A list of allowed values needs one switch per value and "exactly one switch on" (or "at most one", if all-off is itself a value). A union of intervals needs one switch to choose the interval. The common slip is forgetting the "$\sum y = 1$" row, which lets values add up.

> [!question] Exam-style question (October 2024 MAP 1, question 2, 1.5 points)
> A continuous $x$ must lie in $[0, 2] \cup [4, 7.5]$. Which work? (a) $4y_2 \le x \le 2y_1 + 7.5y_2$, $y_1, y_2 \in \{0, 1\}$, $y_1 + y_2 = 1$; (b) $4y \le x \le 2(1 - y) + 7.5y$, $y \in \{0, 1\}$; (c) $4y_2 - My_1 \le x \le 2y_1 + 7.5y_2$, $y_1 + y_2 = 1$, $M$ large; (d) none of these.

> [!success]- Official answer
>
> *Source: [EXAMS p258]*
>
> **Answer: (a) and (b).** *Why (Claude):* in (a), $y_1 = 1$ gives $0 \le x \le 2$ and $y_2 = 1$ gives $4 \le x \le 7.5$. (b) is the same with one binary, $y = y_2$. In (c), $y_1 = 1$ gives $-M \le x \le 2$, which allows negative $x$; the question doesn't say $x \ge 0$.

> [!question]- Check yourself: two more MAP items
> (1) October 2025, question 2: which represent an integer $0 \le x \le u$? (a) $x = \sum_{i=0}^{u} i\,y_i$, $\sum_{i=0}^{u} y_i = 1$; (b) $x = \sum_{i=0}^{u} y_i$, $\sum_i y_i = 1$; (c) $x = \sum_{i=0}^{u} i\,y_i$, $\sum_i y_i \le 1$; (d) $x = \sum_{i=0}^{u} y_i$, $\sum_i y_i \le 1$; all $y_i$ binary.
>
> (2) November 2024, question 2: with five binaries and $\sum_{i=1}^{5} y_i = 1$, what is $x = y_1 + 2y_2 + 3y_3 + 4y_4 + 5y_5$? (a) continuous in $[0, 5]$; (b) integer in $[0, 5]$; (c) binary; (d) none of these.
>
> *Official answers:* (1) (a) and (c). In (c), all switches off still gives $x = 0$, and $y_0$ simply goes unused. (b) is always 1 and (d) only 0 or 1. (2) (d): exactly one switch is on, so $x$ is an integer from 1 to 5, never 0.
>
> *Source: [EXAMS p263, p277–278]*

**How the MAP asks this:** in five of the eight MAP 1s since 2022, always as multiple choice: the items above, plus the binary expansion in October 2022 (official answer: the $2^{i-1}$ formula is right only with binary $y_i$).

*Sources: [W34 p48–49, p52–53], [EXAMS p200, p214, p243]*

## 4. Big-M: switching a constraint on and off

Chapter 7 used constraints like $x_t \le M y_t$: no production without a setup. The general question is how to make a whole constraint hold only when a binary says so, and how large the constant M must be.

A constraint $a^\top x \le b$ is switched off when its right-hand side is so large that nothing else in the model can break it. So add a large constant M times a switch. A constraint with a term like $M(1 - y)$ or $My$ that turns it off is a **big-M constraint**:

| You want | Write |
|---|---|
| if $y = 1$, then $a^\top x \le b$ | $a^\top x \le b + M(1 - y)$ |
| if $y = 0$, then $a^\top x \le b$ | $a^\top x \le b + My$ |
| if $y = 1$, then $a^\top x \ge b$ | $a^\top x \ge b - M(1 - y)$ |
| if $y = 1$, then $a^\top x = b$ | both the first and the third |
| $x$ may be positive only if $y = 1$ (a linking constraint) | $x \le My$ |

Read the first row with both values of $y$. If $y = 1$, the M term vanishes and the original constraint holds. If $y = 0$, it reads $a^\top x \le b + M$, which must be true for every point the rest of the model allows.

### How large must M be?

M must be at least the largest amount by which $a^\top x$ can exceed $b$, given the model's other limits. Any smaller and the switched-off constraint still cuts off legal points. Any larger is correct, but take the smallest valid value.

> [!tip] Claude's take: why not just M = 1,000,000?
> Branch-and-bound ([[l10-branch-and-bound|Chapter 10]]) solves the problem without integrality at every node, so $y$ may be fractional there. With a huge M, $y = 0.001$ already switches the constraint off, the bounds get weak and the search grows. Exams want a value computed from the data.

### Worked example: the November 2025 MAP 1 re-do, question 3

*Integers $0 \le x \le a$ and $0 \le y \le b$, a binary $z$, constants $a, b, c \ge 0$, and the constraint $x \ge y + c - M(1 - z)$. Suggest a value for M.*

1. **What it does.** If $z = 1$, it says $x \ge y + c$. If $z = 0$, it says $x \ge y + c - M$, and that must hold for every allowed $x$ and $y$.
2. **Rewrite the off case.** It reads $y + c - x \le M$.
3. **Find the largest left side.** Make $y$ as large as possible ($b$) and $x$ as small as possible (0): $b + c - 0 = b + c$.

So $M = b + c$, which is the official answer. Check with numbers, $a = 3$, $b = 2$, $c = 1$: then $M = 3$. With $M = 2$, the legal point $x = 0, y = 2, z = 0$ would need $0 \ge 2 + 1 - 2 = 1$, which is false, so $M = 2$ is too small. (Claude checked small $a, b, c$ by listing every point.)

The same reasoning gave the official answers in Chapter 7. In lot-sizing, production never exceeds the capacity C, so $x_t \le M y_t$ needs $M = C$ (October 2025). In facility location without capacities, a centre never ships more than the total demand, so $M = \sum_j d_j$ (January 2017).

**What just happened.** Big-M adds "$+M \times$ (switch)" to a constraint so that one value of the switch turns it off. M is the largest violation possible in the off case: maximise (left side minus right side) over the model's other bounds. The common slip is putting $My$ where $M(1 - y)$ belongs, which turns the constraint off for the wrong value.

> [!question] Exam-style question (November 2022 MAP 1 re-do, question 1, parts a–b, 3 points)
> Exactly $p$ of $n$ binaries $x_i$ must be 1, and they must be consecutive: for $p = 3$ and $n = 5$, $(1, 1, 1, 0, 0)$ is allowed but $(1, 1, 0, 1, 0)$ isn't.
>
> (a) The model uses: (a) $n$ auxiliary binaries $y_j$; (b) $n$ auxiliary slack variables; (c) $n - p + 1$ auxiliary binaries $y_j$; (d) $n - p + 1$ auxiliary slack variables; in each case one per feasible sequence.
>
> (b) Two constraints needed for the first sequence: (a) $\sum_{i=1}^{p} x_i \le p + M(1 - y_1)$ and $\sum_{i=1}^{p} x_i \ge p - M(1 - y_1)$; (b) the same with the signs of the M terms swapped; (c) the same with $p$ replaced by $M$; (d) as (a), but summing $x_i$ from 1 to $n$.

> [!success]- Official answer
>
> *Source: [EXAMS p17, p225]*
>
> **Answer:** part (a) option (c); part (b) option (a). *Why (Claude):* a run of $p$ ones can start at positions $1, \dots, n - p + 1$, one switch each. The two constraints say "if $y_1 = 1$, the first $p$ variables sum to $p$", an equality switched on as in the table.
>
> The full model (the 2013 final's official answer, for $p = 4$, $n = 10$) has one such pair per run, plus $\sum_j y_j = 1$ and $\sum_i x_i = p$, so nothing outside the chosen run is 1. Any objective works. A block of $p$ binaries sums to between 0 and $p$, so $M = p$ is enough. Claude checked $n = 10$, $p = 4$ by listing: $M = 4$ gives exactly the 7 runs, $M = 3$ loses six of them.

**How the MAP asks this:** "suggest a value for M" (October 2025 and its re-do), the big-M pair above, and the sequencing rows of Chapter 7, section 7 (November 2023 and 2024 re-dos).

*Sources: [W34 p55, p59, p85], [EXAMS p278, p291]*

## 5. Either-or and if-then between constraints

One machine must do two jobs, one at a time. Job 1 takes 3 hours and job 2 takes 2. Let $\sigma_1$ and $\sigma_2$ be their whole-hour start times. Job 2 can't start before hour 1, job 1 must finish by hour 9 and job 2 by hour 7. The goal is to minimise the sum of the finishing times, $(\sigma_1 + 3) + (\sigma_2 + 2)$.

The machine forces a choice. Either job 1 finishes before job 2 starts, $\sigma_2 \ge \sigma_1 + 3$, or job 2 finishes before job 1 starts, $\sigma_1 \ge \sigma_2 + 2$. A pair of constraints of which at least one must hold is an **either-or constraint**.

![[l08-either-or.svg]]
*The feasible start times: two separate groups of points, one per order. Redrawn from the job-sequencing slides.*

The picture shows why an LP can't do this. A region described by linear constraints has no gaps: with any two of its points, it contains the segment between them (Claude). Here the segment from (0, 3) to (3, 1) runs through the forbidden middle. So a binary must choose the group.

### The method

To say "$f(x) \le b$ or $g(x) \le d$" (or both), take a binary $y$ and write

$$f(x) \le b + My, \qquad g(x) \le d + M(1 - y).$$

If $y = 0$, the first constraint holds and the second is switched off; if $y = 1$, the reverse. For "at least one of $k$ systems $A^i x \le b^i$", give each its own switch: $A^i x \le b^i + M_i(1 - y_i)$ and $\sum_i y_i \ge 1$.

### Worked example: the two jobs

1. **Both conditions as "$\le$".** Job 1 first: $\sigma_1 + 3 - \sigma_2 \le 0$. Job 2 first: $\sigma_2 + 2 - \sigma_1 \le 0$.
2. **Add the switches.** $\sigma_1 + 3 - \sigma_2 \le M_1 y$ and $\sigma_2 + 2 - \sigma_1 \le M_2(1 - y)$. So $y = 0$ means job 1 first.
3. **Choose each M.** The other constraints give $0 \le \sigma_1 \le 6$ and $1 \le \sigma_2 \le 5$. The largest value of $\sigma_1 + 3 - \sigma_2$ is $6 + 3 - 1 = 8$, so $M_1 = 8$. The largest of $\sigma_2 + 2 - \sigma_1$ is $5 + 2 - 0 = 7$, so $M_2 = 7$. With $M_1 = 7$, the legal plan $(6, 1)$ (job 2 from 1 to 3, job 1 from 6 to 9) would be lost, since $6 + 3 - 1 = 8 > 7$.
4. **Solve each side.** With $y = 0$, starting job 1 at 0 and job 2 at 3 is best: finishing times 3 and 5, total 8. With $y = 1$, the best is job 2 at 1 and job 1 at 3: finishing times 3 and 6, total 9. So job 1 goes first, with total 8.

Claude checked step 3 by listing all 35 points of the box: with $M_1 = 8$ and $M_2 = 7$, the model allows exactly the 16 points in the figure.

### If-then between constraints

An implication between two constraints is an either-or in disguise. Take "if $f_1(x) > b_1$, then $f_2(x) \le b_2$". By rule v of section 1, it's "$f_1(x) \le b_1$ or $f_2(x) \le b_2$". So the official answer is

$$f_1(x) \le b_1 + M_1 y, \qquad f_2(x) \le b_2 + M_2(1 - y), \qquad y \in \{0, 1\}.$$

The other direction, "if $f_1(x) \le b_1$ then $f_2(x) \le b_2$", becomes "$f_1(x) > b_1$ or $f_2(x) \le b_2$". A MILP can't hold a strict "$>$", so the official answer uses $f_1(x) \ge b_1 + \varepsilon$ for a small $\varepsilon > 0$. With integer data, $\varepsilon = 1$ works (Claude). That gives $f_1(x) \ge b_1 + \varepsilon - My$ and $f_2(x) \le b_2 + M(1 - y)$.

**What just happened.** "Or" between constraints needs one switch per option, and each option is switched off by big-M when its switch says so. An "if A then B" between constraints is "not A, or B". The common slip is forgetting to negate A.

> [!question]- Check yourself: write an implication with numbers
> $x_1$ and $x_2$ are integers from 0 to 5. Write "if $x_1 + x_2 > 4$, then $x_1 - x_2 \le 1$", with valid M values.
>
> *Answer (Claude, checked by listing all 36 points):* "$x_1 + x_2 \le 4$ or $x_1 - x_2 \le 1$" gives $x_1 + x_2 \le 4 + M_1 y$ and $x_1 - x_2 \le 1 + M_2(1 - y)$. The largest $x_1 + x_2 - 4$ is $10 - 4 = 6$, so $M_1 = 6$. The largest $x_1 - x_2 - 1$ is $5 - 0 - 1 = 4$, so $M_2 = 4$ is valid. Even $M_2 = 3$ works: it only has to cover points where the first option holds, and $x_1 + x_2 \le 4$ keeps $x_1 - x_2 - 1 \le 3$.

**How the MAP asks this:** not as its own item since 2022, but the sequencing rows of Chapter 7 are this trick with one switch per pair of jobs. Older papers asked for full models: a union of three constraint sets (January 2015) and the two implications above (January 2017 and 2018 re-dos).

*Sources: [W34 p54–56, p86], [W56 p13–15], [EXAMS p134, p151]*

## 6. "The largest of" and "the smallest of"

Chapter 7's makespan is the latest completion time, $\max_j C_j$, and you minimise it. A maximum isn't linear, but minimising one is easy. Here's the picture:

![[l08-min-max.svg]]
*Claude's example in the style of the slides' "rubber band": three lines and, in green, their maximum. Minimising pushes the band down; its lowest point is the answer.*

Picture a rubber band, $\alpha$, that must stay above every line: $\alpha \ge 10 - 2x$, $\alpha \ge 1 + x$ and $\alpha \ge 3x - 11$. Minimising $\alpha$ pushes the band down until it rests on the highest line at each $x$, the green curve. So "minimise the maximum" is a plain LP:

$$\min\ \alpha \quad \text{subject to} \quad \alpha \ge 10 - 2x, \quad \alpha \ge 1 + x, \quad \alpha \ge 3x - 11, \quad 0 \le x \le 8, \quad \alpha \text{ free}.$$

### Worked example: the lowest point of the band

1. **Find the top line.** The first line is highest for $x \le 3$, the second for $3 \le x \le 6$ and the third from 6 on (where $1 + x = 3x - 11$).
2. **Find the lowest point.** The green curve falls until $x = 3$ and rises after, so its lowest point is where the first two lines cross: $10 - 2x = 1 + x$ gives $x = 3$.
3. **The value:** $\alpha = 1 + 3 = 4$. Check the third line: $3 \cdot 3 - 11 = -2 \le 4$. ✓

The variable $\alpha$ is free (it may be negative), because a maximum of linear functions can be below zero. [[l02-lp-models-and-graphical-method#4. Forms of an LP and how to convert between them|Chapter 2, section 4]] shows how to handle a free variable.

### The four cases

| Objective | Linear version | Binaries? |
|---|---|---|
| minimise $\max_p f_p(x)$ | $\min \alpha$, with $\alpha \ge f_p(x)$ for every $p$ | no |
| maximise $\min_p f_p(x)$ | $\max \alpha$, with $\alpha \le f_p(x)$ for every $p$ | no |
| minimise $\min_p f_p(x)$ | $\min \alpha$, with $\alpha \ge f_p(x) - M_p y_p$ for every $p$, and $\sum_p y_p = k - 1$ | yes |
| maximise $\max_p f_p(x)$ | $\max \alpha$, with $\alpha \le f_p(x) + M_p y_p$ for every $p$, and $\sum_p y_p = k - 1$ | yes |

Here $k$ is the number of functions. Why do the last two need binaries? Minimising $\alpha$ with $\alpha \ge$ every function gives the *largest* of them. Instead, $\alpha$ must sit above one chosen function, the one with $y_p = 0$, while big-M switches the other $k - 1$ rows off. The solver picks both the function and $x$.

For M, the slides take $M_p = u_p - l$, where $u_p$ is an upper bound on $f_p$ and $l$ a lower bound on all the functions. Then a switched-off row says $\alpha \ge f_p(x) - (u_p - l)$, whose right side is at most $l$, so it never bites (Claude's explanation).

> [!example]- The slides' min-min example, checked
> Minimise $\min\{-x_1 + 2x_2,\ 3x_1 - 2x_2,\ 2x_2 - x_3\}$ subject to $2x_1 + 5x_2 - x_3 \le 12$, $2x_1 + x_2 + x_3 \le 5$, $x \ge 0$. From $x_1 \le 2.5$ and $x_2, x_3 \le 5$ (the second constraint), the slides take the bounds $u = (10, 8, 10)$ and $l = -10$:
>
> $$\min\ \alpha \quad \text{s.t.} \quad \alpha \ge (-x_1 + 2x_2) - 20y_1, \quad \alpha \ge (3x_1 - 2x_2) - 18y_2, \quad \alpha \ge (2x_2 - x_3) - 20y_3, \quad y_1 + y_2 + y_3 = 2.$$
>
> The optimum is $\alpha = -\tfrac{17}{3}$ at $x = (0, \tfrac{17}{6}, \tfrac{13}{6})$, with $y_2 = 0$: the second function is the chosen one. *Claude's check:* minimising each function alone gives $-\tfrac52$, $-\tfrac{17}{3}$ and $-5$, and the smallest is $-\tfrac{17}{3}$.

**What just happened.** "Minimise the largest" and "maximise the smallest" push $\alpha$ against all the functions at once: an LP. "Minimise the smallest" and "maximise the largest" need $\alpha$ against one chosen function: binaries and big-M. The common slip is writing $\alpha \ge f_p$ for a min-min.

> [!question] Exam-style question (November 2021 exam, part II, question 2, 2 points)
> The objective is $\min_{x \in X} \min_{\ell = 1, \dots, p} f_\ell(x)$, where the $f_\ell$ are linear and never negative. Which are true? (a) It can be modelled with 0–1 variables. (b) The inner $\min_\ell f_\ell(x)$ can be replaced by $\max_\ell \{-f_\ell(x)\}$. (c) The inner min can be replaced by a variable $\alpha \ge 0$ with $\alpha \le f_\ell(x)$ for every $\ell$. (d) In (c), $\alpha$ must be free.

> [!success]- Official answer
>
> *Source: [EXAMS p200]*
>
> **Answer: (a) only.** *Why (Claude):* (b) drops a sign: $\min_\ell f_\ell = -\max_\ell(-f_\ell)$. (c) is the max-min trick; minimising $\alpha$ under it just drives $\alpha$ to 0. (d) doesn't repair (c).

**How the MAP asks this:** in a MAP, only through the makespan (October 2022, Chapter 7). Older papers asked to linearise a $\max\{x_1, x_2\}$ in the objective and a constraint (2013 final), the minimum of three linear functions (2016 and 2017 1st partials) and the maximum of three (2020 re-do).

*Sources: [W34 p41–44, p60–61, p64–67], [EXAMS p18, p117]*

## 7. Absolute values

Three houses stand at positions 1, 2 and 6 along a street. Where should the bus stop $c$ go so that the total walking distance, $|c - 1| + |c - 2| + |c - 6|$, is as small as possible? (Claude's example.) An absolute value isn't linear, but it's a maximum: $|t| = \max\{t, -t\}$. So section 6's trick applies.

**Model 1.** Give each term its own variable, $\alpha_i \ge c - b_i$ and $\alpha_i \ge -(c - b_i)$, where $b_i$ is house $i$'s position, and minimise $\sum_i \alpha_i$. Minimising pushes each $\alpha_i$ down onto the larger of $c - b_i$ and $b_i - c$, which is $|c - b_i|$.

**Model 2.** Split each difference into a positive and a negative part: $c - b_i = \alpha_i^+ - \alpha_i^-$ with $\alpha_i^+, \alpha_i^- \ge 0$, and minimise $\sum_i (\alpha_i^+ + \alpha_i^-)$. At the optimum, one of each pair is 0, as with earliness and tardiness in Chapter 7: lowering both keeps the equation and saves cost.

### Worked example: the bus stop

Model 1 written out is: minimise $\alpha_1 + \alpha_2 + \alpha_3$ subject to

$$\alpha_1 \ge c - 1,\ \alpha_1 \ge 1 - c, \qquad \alpha_2 \ge c - 2,\ \alpha_2 \ge 2 - c, \qquad \alpha_3 \ge c - 6,\ \alpha_3 \ge 6 - c.$$

Its optimum is $c = 2$ with $\alpha = (1, 0, 4)$ and total 5. Try the neighbours: $c = 1$ gives $0 + 1 + 5 = 6$ and $c = 3$ gives $2 + 1 + 3 = 6$. Moving away from the middle house always adds more than it saves, so the best stop is the median (Claude).

The general version is the **L1 norm** problem: the L1 norm of a vector is the sum of the absolute values of its entries, and $\min \lVert Ax - b \rVert_1$ minimises $\sum_i |a^i x - b_i|$, where $a^i$ is row $i$ of $A$. Both models apply row by row.

> [!warning] Only when the absolute value is being minimised
> Both models rely on the objective pushing $\alpha$ down, so $|\cdot|$ must carry a positive weight in a minimisation. A bound is easier still: $|t| \le k$ is simply $-k \le t \le k$. Maximising $|t|$ needs a binary (Claude).

**What just happened.** $|t| = \max\{t, -t\}$, so minimising it is a min-max: one variable above both $t$ and $-t$. Or split $t$ into two non-negative parts and pay for both. The common slip is letting $\alpha^+$ and $\alpha^-$ be free.

> [!question]- Check yourself: the January 2014 re-do, question 1.2 (2 points)
> Give two linear versions of: minimise $5x_1 + 2|x_2|$ subject to $x_1 + x_2 \ge 9$.
>
> *Official answer:* (1) minimise $5x_1 + 2\alpha$ subject to $\alpha \ge x_2$, $\alpha \ge -x_2$, $x_1 + x_2 \ge 9$. (2) Write $x_2 = \alpha^+ - \alpha^-$: minimise $5x_1 + 2\alpha^+ + 2\alpha^-$ subject to $x_1 + \alpha^+ - \alpha^- \ge 9$, $\alpha^+, \alpha^- \ge 0$.
>
> *Claude's note:* as printed, $x_1$ has no sign limit, so the problem is unbounded ($x_1 \to -\infty$). With $x_1 \ge 0$, the optimum is $x_1 = 0$, $x_2 = 9$, $z = 18$.
>
> *Source: [EXAMS p48]*

**How the MAP asks this:** not in a MAP since 2022. The 2021 and 2022 exams had a 1-point statement question: true were "it can be linearised" and "it equals $\min \sum_i |a^i x - b_i|$"; the split with *free* $\alpha^+, \alpha^-$ was false. The 2014, 2016 and 2019 papers asked for the model.

*Sources: [W34 p81, p87, p91–92], [EXAMS p200, p206]*

## 8. The rest of the catalogue

Apart from fixed costs, which Chapter 7 already uses, these tricks were asked at most once or twice and never in a MAP. Learn to recognise them.

| Trick | When | Linear version | Asked |
|---|---|---|---|
| Fixed cost | a cost $c_j x_j + k_j$ that is paid only if $x_j > 0$ | $\min \sum_j (c_j x_j + k_j y_j)$ with $x_j \le M_j y_j$ | Chapter 7's location and lot-sizing; 2019 1st partial |
| Two integers must differ | $x \ne y$, with $0 \le x \le u_x$, $0 \le y \le u_y$ | $x \ge y + 1 - (u_y + 1)z$ and $y \ge x + 1 - (u_x + 1)(1 - z)$ | never |
| Fewest constraints to drop | the system $a^i x \le b_i$ is infeasible | $a^i x \le b_i + M_i y_i$, $\min \sum_i y_i$ | 2013 and 2017 2nd partials |
| Fewest unsatisfied equations | $Ax = b$ can't all hold | $a^i x + e_i' - e_i'' = b_i$, $e_i' + e_i'' \le M y_i$, $\min \sum_i y_i$ | 2013 final |
| Linear-fractional objective | a ratio of two linear functions of binaries | below | 2012 1st partial |
| Piecewise-linear function | a cost made of straight pieces | below | 2015 1st partial |

> [!warning] Read the 2013 answer with its correction
> The printed answer for the fewest unsatisfied equations has $My_i \ge e_i' - e_i''$, and a lecturer's note on the page corrects it to $e_i' + e_i''$. With a minus, a deviation with $e_i'' > e_i'$ would go uncounted.

### Fractions

The 2012 paper asked: maximise $\dfrac{2 + 8x_1 + 6x_2}{1 + 2x_1 + 3x_2}$ with $x_1, x_2$ binary, subject to $-2x_1 + 2x_2 \le 4$ and $8x_1 + 2x_2 \le 19$. A function like this, one linear function divided by another, is a **linear-fractional function**.

Let a free variable $\alpha$ stand for the ratio. Multiply out: $\alpha(1 + 2x_1 + 3x_2) = 2 + 8x_1 + 6x_2$. The products $\alpha x_1$ and $\alpha x_2$ are binary times continuous, so section 2's rule replaces each by $z_j$, with $L = 0$. For $U$, the ratio is at most the largest numerator over the smallest denominator, $(2 + 8 + 6)/1 = 16$. The official answer:

$$\max\ \alpha \quad \text{s.t.} \quad \alpha + 2z_1 + 3z_2 = 2 + 8x_1 + 6x_2, \quad z_j \le 16x_j, \quad z_j \le \alpha, \quad z_j \ge \alpha - 16(1 - x_j), \quad z_j \ge 0,$$

plus the two original constraints. *Claude's check:* the four binary choices give ratios 2, $\tfrac{10}{3}$, 2 and $\tfrac83$, all feasible, so the optimum is $x_1 = 1$, $x_2 = 0$ with $\alpha = \tfrac{10}{3}$. For every choice, the constraints force $\alpha$ to be exactly the ratio.

### Piecewise-linear functions

A **piecewise-linear function** is made of straight pieces. The points where two pieces meet are its **breakpoints**. The slides' example is $f(x) = 3 + 4x$ on $[0, 2]$, $15 - 2x$ on $[2, 3]$ and $6 + x$ on $[3, 7]$, with breakpoints $(0, 3)$, $(2, 11)$, $(3, 9)$ and $(7, 13)$:

![[l08-piecewise.svg]]
*The function and its four breakpoints. Weights on neighbouring breakpoints give points on the graph; weights on far-apart ones give the red dashed chord. Redrawn from the slides.*

Write $x$ as a weighted average of two neighbouring breakpoints, and $f$ as the same average of their heights, with weights $\lambda_1, \dots, \lambda_4 \ge 0$ that add up to 1. For example, $x = 5 = \tfrac12 \cdot 3 + \tfrac12 \cdot 7$ gives $f = \tfrac12 \cdot 9 + \tfrac12 \cdot 13 = 11$, which is $6 + 5$. ✓ Far-apart breakpoints land off the graph: $\lambda_1 = \tfrac14$, $\lambda_4 = \tfrac34$ gives $(5.25, 10.5)$, but $f(5.25) = 11.25$.

So add one binary per piece, choose exactly one, and allow positive weights only on the chosen piece's two ends:

$$
\begin{aligned}
& x = 0\lambda_1 + 2\lambda_2 + 3\lambda_3 + 7\lambda_4, \qquad f = 3\lambda_1 + 11\lambda_2 + 9\lambda_3 + 13\lambda_4, \qquad \textstyle\sum_i \lambda_i = 1,\\
& \lambda_1 \le y_1, \quad \lambda_2 \le y_1 + y_2, \quad \lambda_3 \le y_2 + y_3, \quad \lambda_4 \le y_3, \qquad y_1 + y_2 + y_3 = 1, \quad \lambda_i \ge 0.
\end{aligned}
$$

This is the form of the official answer to the 2015 question. Claude checked it on a grid of $x$ values: it gives exactly $f(x)$.

> [!warning] Two slips in the general slide
> The general slide writes $\lambda_i \le y_{i-1} - y_i$. With a minus, choosing piece 2 gives $\lambda_2 \le -1$, so only piece 1 is ever usable; it must be a plus, as in the 2015 official answer. It also calls the $\lambda_i$ "strictly positive"; $\ge 0$ is enough.

> [!tip] Claude's take: when you don't need binaries
> If the slopes only increase, the function is the maximum of its lines, and minimising it is section 6's LP. Binaries are needed when a slope falls, as above or in a volume discount like the 2015 cost $25x$, $20x + 2500$, $15x + 7500$.

> [!question]- Check yourself: the weights for $x = 2.5$
> Which binary is on, which weights are positive, and what is $f$?
>
> *Answer:* 2.5 lies on the second piece, so $y_2 = 1$ and only $\lambda_2, \lambda_3$ may be positive. $2\lambda_2 + 3\lambda_3 = 2.5$ with $\lambda_2 + \lambda_3 = 1$ gives $\lambda_2 = \lambda_3 = \tfrac12$, so $f = \tfrac12 \cdot 11 + \tfrac12 \cdot 9 = 10$. Check: $15 - 2 \cdot 2.5 = 10$. ✓

**How the MAP asks this:** not at all since 2022, apart from fixed costs inside Chapter 7's models.

*Sources: [W34 p51, p58–59, p68–80, p89], [EXAMS p2, p24, p40, p89]*

## Key takeaways

- A rule between binaries forbids some switch combinations. Write it in CNF; each clause becomes "total $\ge 1$", with $1 - x$ for a negated literal. "If $i$ then $j$ or $k$" is $x_i \le x_j + x_k$; "if $i$ and $j$ then $k$" is $x_i + x_j \le x_k + 1$.
- $z = \prod_j x_j$: $z \le x_j$ for every $j$, $z \ge \sum_j x_j - (n - 1)$, $z \ge 0$. Half-product questions want one side only.
- Allowed values get one switch each with $\sum y = 1$; an integer up to $u$ can use $\lceil \log_2(u+1) \rceil$ bits; a union of two intervals needs one switch.
- Big-M: "$+M(1 - y)$" switches a constraint off when $y = 0$. Take M as the largest violation possible in the off case, computed from the model's bounds.
- Either-or: one switch per option, $f \le b + My$ and $g \le d + M(1 - y)$. "If A then B" between constraints is "not A, or B"; a strict "$>$" becomes "$\ge b + \varepsilon$".
- Min-max and max-min are LPs with one free $\alpha$; min-min and max-max need binaries. $|t| = \max\{t, -t\}$, so minimising absolute values is an LP too.

## Words to know

| Term | Meaning |
|---|---|
| linearise | Rewrite a non-linear condition as linear constraints, often with extra variables |
| literal | A statement one binary variable can model, or its negation |
| clause | Literals joined by OR; true when at least one literal is true |
| conjunctive normal form | Clauses joined by AND (CNF); each clause becomes one "total $\ge 1$" inequality |
| auxiliary variable | A variable added only to model a condition, such as $z = x_4 x_5$ |
| binary expansion | Writing an integer as $\sum_i 2^{i-1} y_i$ with binary bits $y_i$ |
| big-M constraint | A constraint with a term $M(1 - y)$ or $My$ that switches it off for one value of $y$ |
| either-or constraint | Two constraints of which at least one must hold; one binary chooses which |
| L1 norm | The sum of the absolute values of a vector's entries |
| linear-fractional function | A linear function divided by another linear function |
| piecewise-linear function | A function made of straight pieces joined at breakpoints |
| breakpoints | The points where the pieces of a piecewise-linear function meet |

## What to skip

- **The contents, the consultancy list and the overview of non-linearities (W34 p38–40):** background.
- **The 3-D plots of the min-min example (W34 p62–63):** they show shapes, not anything you compute.
- **The harder exercises (W34 p84 example 2, p87 exercise 2, p88 exercise 6, p90):** "two consecutive literals true", a chain of absolute values, "$\min_j x_j \le x \le \max_j x_j$" and the subset-assignment research exercise. Never examined.
- **Right-hand sides with levels (W34 p57):** a list of allowed values, as in section 3, on the right-hand side. Never asked.

## Practice

- **Warm-up:** the check questions in sections 1, 2, 3, 5, 7 and 8.
- **Every MAP 1 item since 2022:** the makespan and sequencing items are listed in Chapter 7. The official answers are the ticks and handwriting in the scans, and the answer table on each 2025 cover.

| Paper | Item | Where it's taught |
|---|---|---|
| [[map1-2022-10-17\|October 2022 MAP 1]], Q2, Q3, Q5 | binary expansion; at most $k$; CNF rules | [[l08-modelling-tricks#3. Integer and discrete values from binaries\|Section 3]], [[l08-modelling-tricks#1. Rules between yes/no decisions\|section 1]] |
| [[map1-redo-2022-11-14\|November 2022 re-do]], Q1a–b, Q2, Q4 | consecutive ones with big-M; $xyz$; "$k$ if $i$ and $j$" | [[l08-modelling-tricks#4. Big-M: switching a constraint on and off\|Section 4]] (worked), [[l08-modelling-tricks#2. Products of binary variables\|section 2]], section 1 (worked) |
| [[map1-2023-10-11\|October 2023 MAP 1]], Q2, Q3 | product of $n$ binaries; $z = 0$ if $x = y = 0$ | Section 2 (worked) |
| [[map1-redo-2023-11-06\|November 2023 re-do]], Q2, Q3, Q4 | $z = 1$ if $x = y = 1$; $x \in \{2, 3, 4, 7\}$; at most $k$ | Sections 2, 3 (worked) and 1 |
| [[map1-2024-10-04\|October 2024 MAP 1]], Q2, Q3 | $[0, 2] \cup [4, 7.5]$; exactly $k$ | Section 3 (worked), section 1 |
| [[map1-redo-2024-11-06\|November 2024 re-do]], Q2, Q3 | $\sum_i i\,y_i$ with $\sum y = 1$; $z \le nx$, $z \le ny$ | Sections 3 and 2 |
| [[map1-2025-10-03\|October 2025 MAP 1]], Q1c, Q2, Q3 | $M = C$; integer by one switch per value; $y_1 \le y_2 + y_3$ | Sections 4, 3 and 1 (all worked) |
| [[map1-redo-2025-11-05\|November 2025 re-do]], Q1c, Q2, Q3 | neighbour rule; $xyz$; a value for M | Sections 1, 2 and 4 (worked) |

- **The 2021 and 2022 exams:** [[final-2021-11-25#II.1|November 2021]] II.1–II.3 (sections 3, 6 and 7) and [[final-2022-02-23#II.1|February 2022]] II.1–II.3 (sections 2 and 7), worked on the paper pages.
- **Older open questions:** write the model, then compare with the official answer.

| Paper | Question | Page in EXAMS |
|---|---|---|
| November 2012 1st partial, 1.2 | linear-fractional objective | p2 |
| January 2013 final, A1.1–A1.2 | consecutive ones ($p = 4$, $n = 10$); $\max\{x_1, x_2\}$ | p17–18 |
| November 2013 1st partial, 1.2 | $xy$ with $x$ binary, $y$ free | p33 |
| December 2013 2nd partial, 1.1 | fewest constraints to drop | p40 |
| January 2014 re-do, 1.2 | $\lvert x_2 \rvert$ two ways | p48 |
| January 2015 1st re-do, 1.1–1.2 | union of three constraint sets; integer by binaries (no official answer) | p73–74 |
| October 2015 1st partial, 1.1–1.2 | piecewise-linear cost; union of $n$ intervals | p89–90 |
| October 2016 1st partial, 1.2 | minimum of three linear functions | p117 |
| January 2017 2nd re-do, 1.1 | satisfiability of a CNF | p128 |
| January 2017 1st re-do, 1.2 | "if $f_1 > b_1$ then $f_2 \le b_2$" | p134 |
| January 2018 1st re-do, 1.1–1.2 | $\min \prod_j x_j$; "if $f_1 \le b_1$ then $f_2 \le b_2$" | p150–151 |

## Slide map

| Section | Slides and papers (PDF pages) |
|---|---|
| 1. Rules between yes/no decisions | W34 p45–47, p82–84 · EXAMS p214, p226, p243, p258, p279, p289–290 |
| 2. Products of binary variables | W34 p47–48, p50 · EXAMS p33, p150, p206, p225, p238, p243, p263, p289, p291 |
| 3. Integer and discrete values | W34 p48–49, p52–53 · EXAMS p200, p214, p243, p258, p263, p277–278 |
| 4. Big-M | W34 p55, p59, p85 · EXAMS p17, p225, p278, p291 |
| 5. Either-or and if-then | W34 p54–56, p86 · W56 p13–15 · EXAMS p134, p151 |
| 6. Largest and smallest | W34 p41–44, p60–61, p64–67 · EXAMS p18, p117, p200 |
| 7. Absolute values | W34 p81, p87, p91–92 · EXAMS p48, p200, p206 |
| 8. The rest of the catalogue | W34 p51, p58–59, p68–80, p89 · EXAMS p2, p24, p40, p89 |
| Skipped (see What to skip) | W34 p38–40, p57, p62–63, p84 (part), p87–88 (parts), p90 |
