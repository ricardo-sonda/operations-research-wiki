---
title: "Chapter 12 · Network flows and the network simplex"
type: lecture
chapter: 12
sources: [W910, MCNFN, NFEX, EXR, EXAMS]
map: 2
tier: must
hours: 3
topics: []
tags: [lecture, network-flows]
updated: 2026-12-05
---

> [!abstract] In this chapter
> Many OR problems are about moving goods through a network as cheaply as possible. You'll learn the one model that covers them all, how to check that a flow is feasible, why its LP answer is automatically a whole number, and the network simplex method: the simplex method drawn on a graph. MAP 2: every MAP 2 and re-do from 2022 to 2025 had a feasible-flow question. Time: about 3 hours.

## Before you start

- **[[l04-simplex-tableau|Chapter 4]]:** basis, reduced costs, entering and leaving variables, pivoting. The network simplex reuses every one of them.
- **[[l05-duality|Chapter 5]]:** dual variables and [[l05-duality#5. Complementary slackness the dual solution for free|complementary slackness]]. The node "potentials" of this chapter are dual variables.
- **Graphs from TDT4120:** directed arcs, paths, cycles and spanning trees. Nothing more is assumed.

## What you'll be able to do

- Write the minimum cost network flow LP for a network with costs, bounds, supplies and demands.
- Decide whether a given flow is feasible, choose supplies that make it feasible, or build a feasible flow by hand.
- Say what a totally unimodular matrix is, and why it makes the LP answer integer.
- Check a flow for optimality with the network simplex and do the next iteration: potentials, reduced costs, entering arc, cycle, Δ, leaving arc, new cost.
- Write shortest path, maximum flow, transportation and assignment as special cases of one model.

## 1. A network with costs, bounds and supplies

You run a small distribution system. A factory at node 1 produces 10 units a day, a market at node 5 needs 10 units, and nodes 2, 3 and 4 are warehouses that goods pass through. Each road has a cost per unit shipped, and a minimum and a maximum load. How do you ship everything as cheaply as possible?

A **network** is a directed graph with numbers attached to its arcs and nodes. Write $m$ for the number of nodes and $n$ for the number of arcs. An arc $(i, j)$ goes from its tail $i$ to its head $j$, and it carries three numbers:

- $c_{ij}$, the cost per unit sent along the arc;
- $l_{ij}$, the lower bound: at least this much must go through;
- $u_{ij}$, the upper bound: at most this much can go through.

Pictures write the bounds as $[l_{ij}, u_{ij}]$ next to the arc.

Each node $i$ carries one number $b_i$. If $b_i > 0$, node $i$ is a supply node: it puts $b_i$ units into the network. If $b_i < 0$, it's a demand node: it takes $\lvert b_i \rvert$ units out. A node with $b_i = 0$ is a **transhipment node**: goods only pass through it.

The unknowns are the amounts shipped. The **flow** on arc $(i, j)$, written $x_{ij}$, is the number of units sent along it. Here's the running example of this chapter, with each arc labelled "cost · bounds · current flow":

```mermaid
flowchart LR
  n1(("1<br/>b = 10")) -->|"7 · [2,10] · 6"| n2(("2<br/>b = 0"))
  n1 -->|"8 · [0,5] · 4"| n3(("3<br/>b = 0"))
  n2 -->|"5 · [0,1] · 0"| n3
  n2 -->|"9 · [0,6] · 6"| n4(("4<br/>b = 0"))
  n3 -->|"6 · [0,2] · 2"| n4
  n3 -->|"5 · [0,4] · 2"| n5(("5<br/>b = −10"))
  n4 -->|"4 · [0,8] · 8"| n5
```

The **minimum cost network flow (MCNF) problem** asks for flows that carry all the supply to the demands, at minimum total cost, without breaking any arc's bounds. The course assumes three things: the graph is connected; the bounds and the $b_i$ are integers; and total supply equals total demand, so all the $b_i$ add up to 0. Here $10 + 0 + 0 + 0 - 10 = 0$.

**What just happened.** A network problem has three kinds of numbers: arc costs, arc bounds and node supplies. The common slip is the sign of $b_i$: supply positive, demand negative.

> [!question]- Check yourself: the current flow costs how much, and does it respect every bound?
> Cost: $7 \cdot 6 + 8 \cdot 4 + 5 \cdot 0 + 9 \cdot 6 + 6 \cdot 2 + 5 \cdot 2 + 4 \cdot 8 = 42 + 32 + 0 + 54 + 12 + 10 + 32 = 182$. Every flow lies inside its bounds; notice that $x_{12} = 6$ respects the lower bound 2.

**How the MAP asks this:** the MAP 2 feasible-flow questions draw their networks in exactly this notation, with $[l, u]$ on the arcs and $b$ on the nodes [EXAMS p285].

*Sources: [W910 p7–9, p14, p19], [MCNFN p1]*

## 2. The model as a linear program

A solver needs equations, and two kinds of constraint capture everything.

The first is **flow conservation**: at every node, the flow going out minus the flow coming in equals $b_i$. A supply node sends out $b_i$ more than it receives. A demand node receives $\lvert b_i \rvert$ more than it sends. A transhipment node sends out exactly what it receives, like a junction in a water pipe.

The second is the bounds: $l_{ij} \le x_{ij} \le u_{ij}$ on every arc. So the MCNF model reads:

$$
\begin{aligned}
\min\ & \sum_{(i,j)} c_{ij} x_{ij} \\
\text{s.t.}\ & \sum_{j:\,(i,j)} x_{ij} - \sum_{j:\,(j,i)} x_{ji} = b_i && \text{for every node } i \\
& l_{ij} \le x_{ij} \le u_{ij} && \text{for every arc } (i, j)
\end{aligned}
$$

The first sum runs over the arcs leaving $i$, the second over the arcs entering $i$. In words: minimise the shipping cost, keep every node balanced, and keep every arc within its bounds.

For the running example, the objective is $\min\ 7x_{12} + 8x_{13} + 5x_{23} + 9x_{24} + 6x_{34} + 5x_{35} + 4x_{45}$, and the five conservation constraints are:

$$
\begin{aligned}
x_{12} + x_{13} &= 10 && \text{(node 1)}\\
-x_{12} + x_{23} + x_{24} &= 0 && \text{(node 2)}\\
-x_{13} - x_{23} + x_{34} + x_{35} &= 0 && \text{(node 3)}\\
-x_{24} - x_{34} + x_{45} &= 0 && \text{(node 4)}\\
-x_{35} - x_{45} &= -10 && \text{(node 5)}
\end{aligned}
$$

Then come the bounds: $2 \le x_{12} \le 10$, $0 \le x_{13} \le 5$, and so on for every arc.

Look at the coefficients column by column. Each arc's variable appears in exactly two rows: with $+1$ at its tail (flow leaving) and $-1$ at its head (flow arriving). The table of these coefficients, with one row per node and one column per arc, is called the **node-arc incidence matrix**, written $A$. The whole model is then $\min c^\top x$ subject to $Ax = b$ and $l \le x \le u$.

| Node | $x_{12}$ | $x_{13}$ | $x_{23}$ | $x_{24}$ | $x_{34}$ | $x_{35}$ | $x_{45}$ | $b_i$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 10 |
| 2 | −1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3 | 0 | −1 | −1 | 0 | 1 | 1 | 0 | 0 |
| 4 | 0 | 0 | 0 | −1 | −1 | 0 | 1 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | −1 | −1 | −10 |

That pattern has a consequence you'll use twice. Add up all five equations: every variable appears once with $+1$ and once with $-1$, so the left side is 0, and the right side is $\sum b_i = 0$. So any one conservation equation follows from the others. One of them is redundant, and only $m - 1$ of them carry information.

**What just happened.** The MCNF model is an ordinary LP: one balance equation per node, two bounds per arc. Since each column of $A$ holds one $+1$ and one $-1$, one equation is redundant; sections 5 and 6 use that.

> [!question]- Check yourself: write the equation for a demand node 6 with $b_6 = -3$, entered by arcs (2, 6) and (4, 6), and left by arc (6, 5)
> Out minus in: $x_{65} - x_{26} - x_{46} = -3$. In words, 3 more units arrive at node 6 than leave it.

**How the MAP asks this:** the January 2015 re-do asked you to build this primal LP for a 6-node network, as part of a 5-point question [EXAMS p79].

*Sources: [W910 p9–10, p13, p15–16], [MCNFN p2]*

## 3. Is this flow feasible?

This is the network question the MAPs ask most: can this flow work?

A flow is a **feasible flow** if it passes two tests:

1. **Bounds:** on every arc, $l_{ij} \le x_{ij} \le u_{ij}$.
2. **Balance:** at every node, flow out minus flow in equals $b_i$.

The MAPs ask it three ways: (a) check a given flow, by running both tests; (b) given a flow and bounds, find the $b_i$: check the bounds, then $b_i$ = out − in at each node; (c) given the $b_i$ and bounds, find a flow, which needs a little search.

> [!tip] Claude's take: a recipe for building a feasible flow
> The slides give no step-by-step method for (c), so here's one.
> 1. Start every arc at its lower bound. Arcs with $l_{ij} > 0$ are now forced to carry something.
> 2. At each node, compute what's still missing: $b_i$ minus (out − in).
> 3. Send the missing units from nodes with leftover supply to nodes with leftover demand, along paths whose arcs still have room ($x_{ij} < u_{ij}$). It's the augmenting-path idea from max flow in TDT4120.
> 4. Watch for bottlenecks: a node with only one arc in or out fixes that arc's flow.
> 5. Run both tests again at the end.

### Worked example: Exercise 11

Exercise 11 of the exercise set gives this network, with supplies $b_1 = 2$, $b_5 = -2$ and $b_2 = b_3 = b_4 = 0$. Each arc shows its bounds:

```mermaid
flowchart LR
  n1(("1<br/>b = 2")) -->|"[1,3]"| n2(("2<br/>b = 0"))
  n1 -->|"[0,4]"| n3(("3<br/>b = 0"))
  n2 -->|"[2,4]"| n4(("4<br/>b = 0"))
  n2 -->|"[0,1]"| n5(("5<br/>b = −2"))
  n3 -->|"[0,1]"| n5
  n4 -->|"[0,2]"| n5
```

Is the flow $x_{12} = 1$, $x_{25} = 1$, all other arcs 0, feasible? If not, how could it be fixed? There's no official solution, so this one is Claude's (checked by listing every integer flow with a script).

**Bounds test.** $x_{24} = 0$, but arc (2, 4) has lower bound 2. Fail.

**Balance test.**

| Node | Out | In | Out − in | $b_i$ | OK? |
|---|---|---|---|---|---|
| 1 | $x_{12} + x_{13} = 1$ | 0 | 1 | 2 | no |
| 2 | $x_{24} + x_{25} = 1$ | $x_{12} = 1$ | 0 | 0 | yes |
| 3 | $x_{35} = 0$ | $x_{13} = 0$ | 0 | 0 | yes |
| 4 | $x_{45} = 0$ | $x_{24} = 0$ | 0 | 0 | yes |
| 5 | 0 | $x_{25} + x_{35} + x_{45} = 1$ | −1 | −2 | no |

So the flow is infeasible twice over: arc (2, 4) is below its lower bound, and only 1 of the 2 units reaches node 5.

**The fix.** Arc (2, 4) must carry at least 2. Node 4 has one arc in, (2, 4), and one arc out, (4, 5), so $x_{45} = x_{24}$. But $x_{45} \le 2$, so both equal exactly 2. Now node 2 sends out $2 + x_{25}$, so it must receive $x_{12} = 2 + x_{25}$. Node 1 only has 2 units to give, so $x_{12} \le 2$, which forces $x_{25} = 0$ and $x_{12} = 2$. Then $x_{13} = 0$ and $x_{35} = 0$.

The fixed flow is $x_{12} = 2$, $x_{24} = 2$, $x_{45} = 2$, all other arcs 0. Both tests pass, and it's the only feasible flow in this network.

**What just happened.** Feasibility is two checks: bounds on every arc and balance at every node. To build a flow, let the lower bounds and the bottleneck nodes force as many values as possible before you choose anything.

> [!question]- Check yourself: November 2024 MAP 2 re-do, question II.4 (2 points)
> A network has supplies $b_1 = 1$, $b_2 = 1$, $b_3 = -1$, $b_4 = 0$, $b_5 = -1$. Arc (1, 3) has bounds $[2, 3]$ and arc (3, 2) has bounds $[0, 1]$. Which statements are correct? (a) The flow on (1, 3) must be at least 2. (b) The flow on (3, 2) must be at most 0. (c) Node 5 is a transhipment node. (d) Node 3 is a supply node.
>
> *Source: [EXAMS p275]*
>
> **Answer: only (a)**, the ticked box. (a) is the lower bound of (1, 3). *Why not the others (Claude):* the upper bound of (3, 2) is 1, not 0; node 5 has $b_5 = -1$, so it's a demand node; node 3 has $b_3 = -1$, so it's a demand node too.

**How the MAP asks this:** a 1.5–2 point question in every MAP 2 and MAP 2 re-do from 2022 to 2025, eight papers in a row. In the October 2025 MAP 2, question 3, you're given a flow on a 5-node network and must choose supplies that make it feasible:

| Arc | (1, 3) | (2, 1) | (2, 4) | (3, 2) | (3, 5) | (4, 3) | (4, 5) | (5, 4) |
|---|---|---|---|---|---|---|---|---|
| Bounds | [0, 3] | [0, 3] | [1, 4] | [0, 2] | [0, 2] | [1, 2] | [0, 2] | [0, 2] |
| Given flow | 2 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p285]*
>
> **Answer:** $b_1 = 2$, $b_2 = 0$, $b_3 = -1$, $b_4 = 1$, $b_5 = -2$ (handwritten on the paper).
>
> **Bounds first.** Every flow lies inside its bounds; the two arcs with lower bound 1, (2, 4) and (4, 3), carry exactly 1. So some choice of $b$ works.
>
> **Then out − in at each node:**
> - Node 1: out $x_{13} = 2$, in $x_{21} = 0$, so $b_1 = 2$.
> - Node 2: out $x_{21} + x_{24} = 0 + 1$, in $x_{32} = 1$, so $b_2 = 0$.
> - Node 3: out $x_{32} + x_{35} = 2$, in $x_{13} + x_{43} = 3$, so $b_3 = -1$.
> - Node 4: out $x_{43} + x_{45} = 2$, in $x_{24} + x_{54} = 1$, so $b_4 = 1$.
> - Node 5: out $x_{54} = 0$, in $x_{35} + x_{45} = 2$, so $b_5 = -2$.
>
> Check (Claude): $2 + 0 - 1 + 1 - 2 = 0$, so supply equals demand. If any flow had broken a bound, no choice of $b$ could make it feasible.

*Sources: [W910 p9], [MCNFN p5–6], [EXR p7], [EXAMS p218–223, p230–235, p246–250, p251–255, p266–276, p283–300]*

## 4. Why the answer comes out in whole units

In [[l10-branch-and-bound|Chapter 10]], the LP relaxation of an integer program usually had fractional corners, so you needed branch-and-bound. Network problems are different: if the bounds and supplies are integers, the simplex method lands on an integer flow by itself. So you can solve them as plain LPs, with no branching and no cuts.

The reason sits in the matrix $A$. A matrix is **totally unimodular** if every square submatrix you can cut out of it (any choice of rows and the same number of columns) has determinant 0, $-1$ or $+1$. The course states the key result as a theorem: if $A$ is totally unimodular and $b$ is integer, every corner of the feasible set is an integer point. And the node-arc incidence matrix of any network is totally unimodular.

Here's a check on the running example's matrix from section 2. Take rows 1 and 2 and columns $x_{12}$ and $x_{13}$:

$$
\det \begin{pmatrix} 1 & 1 \\ -1 & 0 \end{pmatrix} = 1 \cdot 0 - 1 \cdot (-1) = 1.
$$

Now take rows 1, 2, 3 and the columns of the three arcs $x_{12}$, $x_{13}$, $x_{23}$, which form a cycle:

$$
\begin{aligned}
\det \begin{pmatrix} 1 & 1 & 0 \\ -1 & 0 & 1 \\ 0 & -1 & -1 \end{pmatrix} &= 1 \cdot \big(0 \cdot (-1) - 1 \cdot (-1)\big) - 1 \cdot \big((-1)(-1) - 1 \cdot 0\big) + 0 \\
&= 1 - 1 = 0.
\end{aligned}
$$

The zero is no accident: column $x_{12}$ minus column $x_{13}$ plus column $x_{23}$ is the zero vector. The columns of arcs that form a cycle are always linearly dependent. Section 6 uses this fact.

> [!tip] Claude's take: why determinants of ±1 give integers
> A simplex corner solves a square system $B x_B = b'$ with integer data. By Cramer's rule, each $x_j$ is a determinant of integers divided by $\det B$, so $\det B = \pm 1$ gives integers. Section 6 shows it more simply: tree flows are found by adding and subtracting integers.

**What just happened.** The incidence matrix's special structure (one $+1$ and one $-1$ per column) makes it totally unimodular, so network LPs have integer corners. That's why the assignment model of [[l07-building-milp-models|Chapter 7]] can drop its "binary" requirement and still give 0/1 answers.

> [!question]- Check yourself: October 2023 MAP 2, question I.4 (1.5 points)
> An integer matrix $A$ is totally unimodular if: (a) every square submatrix has determinant $-1$ or $+1$; (b) it's a square matrix; (c) every square submatrix has determinant 0; (d) every square submatrix has determinant 0, $-1$ or $+1$.
>
> *Source: [EXAMS p248]*
>
> **Answer: (d)**, the ticked box. *Why not the others (Claude):* (a) is too strict, since the cycle submatrix above has determinant 0; (b) is irrelevant; (c) is false for the $2 \times 2$ example above.

**How the MAP asks this:** a definition question, once in the 2022–2025 MAPs (October 2023, above).

*Sources: [W910 p5, p9, p13], [MCNFN p1–2], [EXAMS p248]*

## 5. The dual: node potentials and reduced costs

You have a feasible flow. Is it the cheapest? In [[l05-duality|Chapter 5]], you answered that kind of question with dual variables and complementary slackness. Networks work the same way, and the dual variables get a name and a meaning.

Each node's conservation equation gets a dual variable $\pi_i$, called the **potential** of node $i$. Each lower bound $x_{ij} \ge l_{ij}$ gets a dual variable $v_{ij} \ge 0$, and each upper bound, written $-x_{ij} \ge -u_{ij}$, gets $w_{ij} \ge 0$. The dual of the MCNF model is then:

$$
\begin{aligned}
\max\ & \sum_i b_i \pi_i + \sum_{(i,j)} \left( l_{ij} v_{ij} - u_{ij} w_{ij} \right) \\
\text{s.t.}\ & \pi_i - \pi_j + v_{ij} - w_{ij} \le c_{ij} && \text{for every arc } (i, j) \\
& v_{ij}, w_{ij} \ge 0, \quad \pi_i \text{ free}
\end{aligned}
$$

You won't solve this dual; what matters is what complementary slackness says about each arc.

The **reduced cost** of arc $(i, j)$ is $\bar c_{ij} = \pi_i - \pi_j - c_{ij}$. The course also writes it $z_{ij} - c_{ij}$, the same notation as the $z_j - c_j$ row of a tableau in [[l04-simplex-tableau|Chapter 4]]. Complementary slackness then splits the arcs into three cases:

| Arc's flow | Which duals are 0 | So the reduced cost is | Optimal when |
|---|---|---|---|
| strictly between its bounds | $v_{ij} = w_{ij} = 0$ | $\bar c_{ij} = 0$ | it must be 0 |
| at its lower bound | $w_{ij} = 0$ | $\bar c_{ij} = -v_{ij}$ | $\bar c_{ij} \le 0$ |
| at its upper bound | $v_{ij} = 0$ | $\bar c_{ij} = w_{ij}$ | $\bar c_{ij} \ge 0$ |

Because one conservation equation is redundant (section 2), the potentials are only fixed up to a constant: add 5 to every $\pi_i$, and every difference $\pi_i - \pi_j$, hence every reduced cost, stays the same. So you may fix one potential at any value; the course sets $\pi_1 = 0$.

### Worked example: potentials for the running example

Section 6 explains why the arcs that get $\bar c_{ij} = 0$ form a tree. For the current flow, the course's tree is (1, 2), (1, 3) and (3, 5), which are strictly between their bounds, plus (3, 4), which sits at its upper bound 2 but is needed to reach node 4. Set $\pi_1 = 0$ and walk out from node 1, solving $\pi_i - \pi_j = c_{ij}$ along each of these arcs:

- Arc (1, 2): $0 - \pi_2 = 7$, so $\pi_2 = -7$.
- Arc (1, 3): $0 - \pi_3 = 8$, so $\pi_3 = -8$.
- Arc (3, 4): $-8 - \pi_4 = 6$, so $\pi_4 = -14$.
- Arc (3, 5): $-8 - \pi_5 = 5$, so $\pi_5 = -13$.

Now price the other three arcs with $\bar c_{ij} = \pi_i - \pi_j - c_{ij}$:

| Arc | Flow, bounds | Status | $\bar c_{ij}$ | Optimal? |
|---|---|---|---|---|
| (2, 3) | 0 in [0, 1] | at lower bound | $-7 - (-8) - 5 = -4$ | yes ($\le 0$) |
| (2, 4) | 6 in [0, 6] | at upper bound | $-7 - (-14) - 9 = -2$ | no (needs $\ge 0$) |
| (4, 5) | 8 in [0, 8] | at upper bound | $-14 - (-13) - 4 = -5$ | no (needs $\ge 0$) |

Two arcs break the optimality conditions, so the flow costing 182 isn't optimal. Section 6 improves it.

> [!tip] Claude's take: what a potential means
> With $\pi_1 = 0$, $-\pi_j$ is the cost of moving one unit from node 1 to node $j$ along tree arcs (going against an arc counts negative). Here $-\pi_4 = 8 + 6 = 14$, the route $1 \to 3 \to 4$. So $\bar c_{ij} = (-\pi_j) - (-\pi_i + c_{ij})$ compares the tree route to $j$ with the route through $i$ and arc $(i, j)$.
>
> For arc (2, 4), the arc route costs $7 + 9 = 16$ against the tree's 14, so $\bar c_{24} = -2$: each unit moved *off* (2, 4) onto the tree route saves 2. The arc is at its upper bound, so it can go down: not optimal.

**What just happened.** Potentials are the dual variables of the balance equations. They come from tree arcs, where $\bar c_{ij} = 0$. Then the sign of $\bar c_{ij}$ on every other arc says whether moving that arc's flow away from its bound would save money.

> [!question]- Check yourself: redo the potentials with $\pi_1 = 5$
> You get $\pi = (5, -2, -3, -9, -8)$. Every potential moves up by 5, so every difference, and every reduced cost, is unchanged: $\bar c_{24} = -2 - (-9) - 9 = -2$ again. That's why fixing one potential at any value is allowed: one conservation equation is redundant.

**How the MAP asks this:** the January 2015 re-do told you to start the potentials at $\pi_1 = 5$ and explain why that's allowed [EXAMS p79].

*Sources: [W910 p10–12, p16, p19–20], [MCNFN p3–8]*

## 6. The network simplex method

Now improve the flow, one arc at a time. The network simplex is the simplex method of [[l04-simplex-tableau|Chapter 4]], with the tableau replaced by a picture.

### The basis is a spanning tree

In Chapter 4, a basis had one basic variable per independent equation. Here there are $m - 1$ independent equations (one is redundant), so a basis has $m - 1$ arcs. Those arcs can't contain a cycle, because a cycle's columns are dependent (section 4). And $m - 1$ arcs without a cycle on $m$ nodes connect them all, so a basis is a spanning tree of the network.

That gives the three sets of a basic solution:

- $T$, the **basic spanning tree**: the $m - 1$ basic arcs. Every arc strictly between its bounds must be in $T$, but $T$ may also hold an arc that sits at a bound (that's a degenerate basis, as in Chapters 3–4).
- $L$: the arcs outside the tree at their lower bound.
- $U$: the arcs outside the tree at their upper bound.

So a non-basic arc sits at one of its bounds, not necessarily at 0. Once $T$ and the non-tree flows are fixed, conservation forces the tree flows.

In the running example, start at a node with only one tree arc. Node 2 sends out $x_{23} + x_{24} = 0 + 6$, so its only tree arc gives $x_{12} = 6$. Node 4 sends out $x_{45} = 8$ and receives $x_{24} = 6$ from outside the tree, so $x_{34} = 2$. Node 5 needs 10 and gets 8 from (4, 5), so $x_{35} = 2$. Finally $x_{13} = 10 - 6 = 4$. Had a tree flow broken a bound, the basis would be infeasible. Here $x_{34}$ comes out at its upper bound 2, so this starting tree is already degenerate.

### The three rules of one iteration

These are Chapter 4's pricing, ratio test and pivoting, in network form.

1. **Pricing.** Compute the potentials from the tree (fix $\pi_1 = 0$, solve $\pi_i - \pi_j = c_{ij}$ on tree arcs) and the reduced costs of the arcs in $L$ and $U$. If every arc in $L$ has $\bar c_{ij} \le 0$ and every arc in $U$ has $\bar c_{ij} \ge 0$, stop: the flow is optimal. Otherwise, pick a violating arc: that's the **entering arc**, written $(k, l)$. Any violating arc may enter; when the course's example has two, it takes the one with the larger $\lvert \bar c_{kl} \rvert$.
2. **Ratio test.** The entering arc plus the tree path joining its two ends forms exactly one cycle. Walk around it in the entering arc's direction. If the entering arc is in $L$, arcs you walk forwards go up and arcs you walk backwards go down; if it's in $U$, both flip. An arc's room is $u_{ij} - x_{ij}$ if it goes up, $x_{ij} - l_{ij}$ if it goes down. The smallest room is $\Delta$, and the arc that hits its bound first is the **leaving arc** (on a tie, pick either).
3. **Pivoting.** Change every cycle arc's flow by $\Delta$ in its direction. Swap the arcs: the entering arc joins $T$, and the leaving arc moves to $L$ or $U$, depending on which bound it hit. The cost drops by exactly $\lvert \bar c_{kl} \rvert \cdot \Delta$.

If the entering arc's own room is the smallest, it simply jumps to its other bound and the tree stays the same.

### Iteration 1

Section 5 found the violators (2, 4) with $\bar c = -2$ and (4, 5) with $\bar c = -5$, both in $U$. Take (4, 5), the larger violation. It's in $U$, so its flow goes down.

The tree path from 5 back to 4 is $5 \to 3$ (arc (3, 5), walked backwards) then $3 \to 4$ (arc (3, 4), walked forwards). So the cycle is $4 \to 5 \to 3 \to 4$:

| Cycle arc | Walked | Change | Flow, bounds | Room |
|---|---|---|---|---|
| (4, 5) entering | forwards | down | 8 in [0, 8] | $8 - 0 = 8$ |
| (3, 5) | backwards | up | 2 in [0, 4] | $4 - 2 = 2$ |
| (3, 4) | forwards | down | 2 in [0, 2] | $2 - 0 = 2$ |

So $\Delta = \min\{8, 2, 2\} = 2$. Arcs (3, 4) and (3, 5) tie; the course picks (3, 4) as the leaving arc. The new flows are $x_{45} = 6$, $x_{35} = 4$, $x_{34} = 0$, and the cost drops by $5 \times 2 = 10$, from 182 to 172.

Arc (3, 5) stays in the tree at its upper bound 4: a degenerate basis, whose effect shows in iteration 2. The course leaves the rest of the run as an exercise; what follows is Claude's, checked by script and by a brute-force search over all integer flows.

### Iteration 2

Now $T = \{(1,2), (1,3), (3,5), (4,5)\}$, $L = \{(2,3), (3,4)\}$ and $U = \{(2,4)\}$. Potentials: $\pi_1 = 0$, $\pi_2 = -7$, $\pi_3 = -8$, $\pi_5 = -8 - 5 = -13$, and from arc (4, 5), $\pi_4 = \pi_5 + 4 = -9$.

| Arc | Status | $\bar c_{ij}$ | Optimal? |
|---|---|---|---|
| (2, 3) | $L$ | $-7 + 8 - 5 = -4$ | yes |
| (3, 4) | $L$ | $-8 + 9 - 6 = -5$ | yes |
| (2, 4) | $U$ | $-7 + 9 - 9 = -7$ | no |

Arc (2, 4) enters, going down. The cycle is $2 \to 4 \to 5 \to 3 \to 1 \to 2$:

| Cycle arc | Walked | Change | Flow, bounds | Room |
|---|---|---|---|---|
| (2, 4) entering | forwards | down | 6 in [0, 6] | 6 |
| (4, 5) | forwards | down | 6 in [0, 8] | 6 |
| (3, 5) | backwards | up | 4 in [0, 4] | **0** |
| (1, 3) | backwards | up | 4 in [0, 5] | 1 |
| (1, 2) | forwards | down | 6 in [2, 10] | $6 - 2 = 4$ |

So $\Delta = 0$ and (3, 5) leaves into $U$. No flow changes and the cost stays 172, but the tree does change. This is a **degenerate pivot**, the network version of the degenerate step in [[l04-simplex-tableau#4. When things go differently the special cases|Chapter 4]]. It's legal and it isn't wasted: the new tree prices the arcs differently.

### Iteration 3

Now $T = \{(1,2), (1,3), (2,4), (4,5)\}$, $L = \{(2,3), (3,4)\}$, $U = \{(3,5)\}$. Potentials: $\pi_1 = 0$, $\pi_2 = -7$, $\pi_3 = -8$, $\pi_4 = -7 - 9 = -16$, $\pi_5 = -16 - 4 = -20$.

| Arc | Status | $\bar c_{ij}$ | Optimal? |
|---|---|---|---|
| (2, 3) | $L$ | $-7 + 8 - 5 = -4$ | yes |
| (3, 4) | $L$ | $-8 + 16 - 6 = 2$ | no (needs $\le 0$) |
| (3, 5) | $U$ | $-8 + 20 - 5 = 7$ | yes |

Arc (3, 4) enters from $L$, going up. The cycle is $3 \to 4 \to 2 \to 1 \to 3$:

| Cycle arc | Walked | Change | Flow, bounds | Room |
|---|---|---|---|---|
| (3, 4) entering | forwards | up | 0 in [0, 2] | 2 |
| (2, 4) | backwards | down | 6 in [0, 6] | 6 |
| (1, 2) | backwards | down | 6 in [2, 10] | 4 |
| (1, 3) | forwards | up | 4 in [0, 5] | **1** |

So $\Delta = 1$ and (1, 3) leaves into $U$. The new flows are $x_{34} = 1$, $x_{24} = 5$, $x_{12} = 5$, $x_{13} = 5$, and the cost drops by $2 \times 1 = 2$, to 170.

### Iteration 4: optimal

Now $T = \{(1,2), (2,4), (3,4), (4,5)\}$, $L = \{(2,3)\}$, $U = \{(1,3), (3,5)\}$. Potentials: $\pi_1 = 0$, $\pi_2 = -7$, $\pi_4 = -16$, $\pi_5 = -20$, and from arc (3, 4), $\pi_3 = -16 + 6 = -10$.

| Arc | Status | $\bar c_{ij}$ | Optimal? |
|---|---|---|---|
| (2, 3) | $L$ | $-7 + 10 - 5 = -2$ | yes |
| (1, 3) | $U$ | $0 + 10 - 8 = 2$ | yes |
| (3, 5) | $U$ | $-10 + 20 - 5 = 5$ | yes |

Every arc passes, so this flow is optimal:

| Arc | (1, 2) | (1, 3) | (2, 3) | (2, 4) | (3, 4) | (3, 5) | (4, 5) |
|---|---|---|---|---|---|---|---|
| Optimal flow | 5 | 5 | 0 | 5 | 1 | 4 | 6 |

Check: $7 \cdot 5 + 8 \cdot 5 + 0 + 9 \cdot 5 + 6 \cdot 1 + 5 \cdot 4 + 4 \cdot 6 = 35 + 40 + 45 + 6 + 20 + 24 = 170$. Every node balances (node 3, for instance, receives $5 + 0$ and sends $1 + 4$). A brute-force search confirms 170 is the minimum, and this flow is the only one that reaches it.

**What just happened.** Each iteration is: potentials from the tree, reduced costs off the tree, enter a violator, find the cycle, push $\Delta$ around it, swap one arc. The most common slip is the direction: for an entering arc at its *upper* bound, the forward arcs go *down*. The second is forgetting that a lower bound like $l_{12} = 2$ limits how far an arc can go down.

> [!question]- Check yourself: in iteration 1, why may arc (2, 3) not enter?
> It's at its lower bound with $\bar c_{23} = -4 \le 0$. The only way to move it is up, and every unit sent along it instead of the tree route would *cost* 4 more. So it already satisfies the optimality condition.

**How the MAP asks this:** "check this flow with the primal network simplex; if it isn't optimal, do the next iteration" was a 4–5 point question in the partials and re-dos from 2012 to 2015 [EXAMS p8, p39, p52, p66, p79]. The 30-minute MAPs since 2022 haven't asked for one, but the bi-objective version returns in [[l15-multi-objective-optimisation#5. The bi-objective network simplex, briefly|Chapter 15]].

*Sources: [W910 p11, p17–23], [MCNFN p4–12]*

## 7. One model, many problems

The MCNF model is general enough to contain most of the network problems in the course. Each one is a choice of supplies, bounds and costs:

| Problem | Supplies $b_i$ | Bounds | Costs | Taught in |
|---|---|---|---|---|
| **Circulation problem**: all nodes are transhipment nodes | all 0 | $[l_{ij}, u_{ij}]$ | $c_{ij}$ | here |
| Maximum flow from $s$ to $t$ | all 0, after adding a return arc $(t, s)$ | $[l_{ij}, u_{ij}]$, return arc $[0, \infty)$ | 0, except the return arc: $-1$ | [[l13-shortest-paths-and-max-flow|Chapter 13]] |
| Shortest path from $s$ to $t$ | $b_s = 1$, $b_t = -1$, others 0 | $[0, 1]$ (the upper bound can be dropped) | $c_{ij}$ | Chapter 13 |
| Shortest paths from $s$ to every node | $b_s = m - 1$, others $-1$ | $[0, m - 1]$ | $c_{ij}$ | Chapter 13 |
| Transportation | supply nodes $b_i > 0$, demand nodes $b_j < 0$; arcs only from supply to demand | $x_{ij} \ge 0$ | $c_{ij}$ | [[l14-transportation-assignment-mst|Chapter 14]] |
| Assignment | transportation with every $b_i = 1$ and every $b_j = -1$ | $x_{ij} \ge 0$ | $c_{ij}$ | Chapter 14 |

The max-flow trick: all the flow reaching $t$ returns to $s$ along the return arc, so the network becomes a circulation, and minimising $-x_{ts}$ maximises the flow from $s$ to $t$.

> [!warning] Two slips in the slides
> The max-flow slide gives the return arc cost $c_{ts} = 1$, but its own objective is "minimise $-x_{ts}$", which means cost $-1$. The all-nodes shortest-path slide writes the supply as $n - 1$, where $n$ is the number of *arcs* in the course's notation; it should be the number of nodes minus 1. See [[gaps]].

> [!example] Claude's example: shortest path as an MCNF
> In the running example, drop the bounds and set $b_1 = 1$, $b_5 = -1$, all other $b_i = 0$, with $0 \le x_{ij} \le 1$. The cheapest route is $1 \to 3 \to 5$, costing $8 + 5 = 13$ (the others cost 17, 18, 20 and 22), so the LP answer is $x_{13} = x_{35} = 1$, all else 0. Section 4 guarantees a whole path, never half a unit on each of two routes.

**What just happened.** Shortest paths, max flow, transportation and assignment are MCNF problems with special numbers, so all have integer LP answers. Chapters 13 and 14 teach a faster algorithm for each.

> [!question]- Check yourself: which supplies turn "send 4 units as cheaply as possible from node 1 to node 5" into an MCNF?
> $b_1 = 4$, $b_5 = -4$, all other $b_i = 0$, with the arcs' own bounds and costs.

**How the MAP asks this:** not directly. The MAPs ask about these problems through their own algorithms (Chapters 13–14), and this table is why those algorithms give integer answers.

*Sources: [W910 p24–29], [MCNFN p2–3]*

## Putting it together

The first partial of November 2012, question 4.1 (5 points), is the classic network-simplex question. A network with $b_1 = 10$ and $b_5 = -10$ (nodes 2–4 are transhipment nodes) has these arcs and initial flow. Check optimality with the primal network simplex; if the flow isn't optimal, do the next iteration.

| Arc | (1, 2) | (1, 3) | (2, 3) | (2, 4) | (3, 4) | (3, 5) | (4, 5) |
|---|---|---|---|---|---|---|---|
| Cost | 3 | 7 | 1 | 2 | 8 | 9 | 4 |
| Bounds | [0, 7] | [0, 6] | [0, 1] | [0, 8] | [0, 3] | [0, 4] | [0, 8] |
| Flow | 4 | 6 | 0 | 4 | 2 | 4 | 6 |

Try it on paper first. It's the same graph as the running example, with new numbers.

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p8–9]*
>
> **Sets.** Four arcs are strictly between their bounds: (1, 2), (2, 4), (3, 4), (4, 5). That's $m - 1 = 4$ arcs, so they form the tree $T$. Then $L = \{(2,3)\}$ and $U = \{(1,3), (3,5)\}$. The cost is $12 + 42 + 0 + 8 + 16 + 36 + 24 = 138$ (Claude).
>
> **Potentials.** $\pi_1 = 0$. Arc (1, 2): $\pi_2 = -3$. Arc (2, 4): $\pi_4 = -3 - 2 = -5$. Arc (3, 4): $\pi_3 - (-5) = 8$, so $\pi_3 = 3$. Arc (4, 5): $\pi_5 = -5 - 4 = -9$.
>
> **Reduced costs.** (2, 3) in $L$: $-3 - 3 - 1 = -7 \le 0$, fine. (1, 3) in $U$: $0 - 3 - 7 = -10 < 0$, violated. (3, 5) in $U$: $3 + 9 - 9 = 3 \ge 0$, fine. So (1, 3) enters.
>
> **Cycle.** (1, 3) is in $U$, so it goes down. Walking $1 \to 3 \to 4 \to 2 \to 1$: (1, 3) forwards, down, room 6; (3, 4) forwards, down, room 2; (2, 4) backwards, up, room $8 - 4 = 4$; (1, 2) backwards, up, room $7 - 4 = 3$. So $\Delta = \min\{6, 2, 4, 3\} = 2$, and (3, 4) leaves into $L$.
>
> **New flow.** $x_{13} = 4$, $x_{34} = 0$, $x_{24} = 6$, $x_{12} = 6$, the rest unchanged. Claude: the cost falls by $10 \times 2 = 20$, to 118.
>
> **Second check (the official answer goes on).** Now $T = \{(1,2), (1,3), (2,4), (4,5)\}$ and $\pi = (0, -3, -7, -5, -9)$. (2, 3) in $L$: $-3 + 7 - 1 = 3 > 0$, violated. (3, 4) in $L$: $-7 + 5 - 8 = -10$, fine. (3, 5) in $U$: $-7 + 9 - 9 = -7 < 0$, violated. So it still isn't optimal, but the question only asked for one iteration.

*Sources: [EXAMS p8–9]*

## Key takeaways

- An MCNF network has a cost and bounds $[l_{ij}, u_{ij}]$ on each arc and a supply $b_i$ on each node (positive supply, negative demand, 0 transhipment). The LP has one balance equation per node, out − in $= b_i$, plus the bounds.
- A flow is feasible if it respects every bound and balances every node. Given a flow, $b_i$ = out − in. To build one, let lower bounds and bottleneck nodes force values first.
- The node-arc incidence matrix is totally unimodular, so with integer data the simplex answer is integer.
- Potentials $\pi_i$ are the duals of the balance equations: fix $\pi_1 = 0$ (any value works) and solve $\pi_i - \pi_j = c_{ij}$ on tree arcs. Reduced cost: $\bar c_{ij} = \pi_i - \pi_j - c_{ij}$.
- Optimal when $\bar c_{ij} \le 0$ on $L$ and $\bar c_{ij} \ge 0$ on $U$. Otherwise a violator enters, $\Delta$ is the smallest room around its cycle, the arc that hits a bound leaves, and the cost falls by $\lvert \bar c_{kl} \rvert \cdot \Delta$.
- A basis is a spanning tree of $m - 1$ arcs. Ties in $\Delta$ leave degenerate trees, and $\Delta = 0$ pivots are legal.
- Shortest path, max flow, transportation and assignment are all MCNF special cases.

## Words to know

| Term | Meaning |
|---|---|
| network | A directed graph with costs and bounds on its arcs and supplies or demands on its nodes |
| transhipment node | A node with $b_i = 0$: goods only pass through it |
| flow | $x_{ij}$, the number of units sent along arc $(i, j)$ |
| minimum cost network flow (MCNF) problem | Send all supplies to the demands at least total cost, within every arc's bounds |
| flow conservation | At each node, flow out minus flow in equals $b_i$ |
| node-arc incidence matrix | The constraint matrix $A$: one row per node, one column per arc, $+1$ at the tail and $-1$ at the head |
| feasible flow | A flow that respects every arc's bounds and balances every node |
| totally unimodular | Every square submatrix has determinant 0, $-1$ or $+1$; with integer data, all corners are integer |
| potential | $\pi_i$, the dual variable of node $i$'s balance equation |
| reduced cost | For an arc, $\bar c_{ij} = \pi_i - \pi_j - c_{ij}$ (also $z_{ij} - c_{ij}$); 0 on tree arcs |
| basic spanning tree | $T$, the $m - 1$ basic arcs; arcs outside it sit at a bound ($L$ lower, $U$ upper) |
| entering arc | A non-tree arc that breaks the optimality condition and joins the tree |
| leaving arc | The cycle arc that hits a bound first when $\Delta$ is pushed; it leaves the tree |
| degenerate pivot | A pivot with $\Delta = 0$: the tree changes but the flow and cost don't |
| circulation problem | An MCNF in which every node is a transhipment node |

## What to skip

- **The pseudocode:** the network simplex in set notation. Know the three rules, not the notation.
- **Solving the dual with $v_{ij}$ and $w_{ij}$:** you only need what it implies, the sign conditions on $\bar c_{ij}$.
- **Finding a starting flow with big-M or two phases:** the course mentions it, but every past question hands you a starting flow.
- **The picture of integer corners:** section 4's determinants say the same thing.
- **The negative-cycle algorithm:** some old papers accept it as an alternative optimality check; it's taught in Chapter 14.

## Practice

**Feasible flows (MAP 2, 1.5–2 points every time).**

- Exercise 11 of the exercise set, [[map2-2025-10-20#Q3|October 2025 MAP 2 question 3]], and [[map2-redo-2024-11-06#II.4|November 2024 MAP 2 re-do question II.4]]: worked in section 3.
- [[map2-redo-2025-11-05#Q3|November 2025 MAP 2 re-do, question 3]] (2 points): the 5-node network of the October 2025 question, now with bounds (1, 3) [0, 3], (2, 1) [0, 1], (2, 4) [0, 4], (3, 2) [0, 2], (3, 5) [0, 2], (4, 3) [0, 1], (4, 5) [0, 2], (5, 4) [0, 2], and supplies $b_1 = 0$, $b_2 = 2$, $b_3 = -2$, $b_4 = b_5 = 0$. Give a feasible flow if one exists.

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p297]*
>
> **Answer:** $x_{13} = 1$, $x_{21} = 1$, $x_{24} = 1$, $x_{43} = 1$, and $x_{32} = x_{35} = x_{45} = x_{54} = 0$ (handwritten on the paper).
>
> *How to find it (Claude):* node 2 must send 2 units to node 3. At most 1 can go through node 1 (arc (2, 1) has upper bound 1), at most 1 through node 4 (arc (4, 3) has upper bound 1), and node 5 has no arc to node 3. So exactly one unit takes each route. Check: nodes 1 and 4 each pass on 1, node 2 sends 2, node 3 receives 2.
>
> Claude: adding the loop $x_{45} = x_{54} = 1$ or $2$ gives other correct answers.

- The other MAP 2 feasibility questions: [[map2-2022-10-31#II.2|October 2022]] (II.2, a circulation whose flow breaks a lower bound), [[map2-redo-2022-11-14#II.3|November 2022 re-do]] (II.3), [[map2-2023-10-25#I.2|October 2023]] (I.2), [[map2-redo-2023-11-06#I.2|November 2023 re-do]] (I.2) and [[map2-2024-10-22#II.3|October 2024]] (II.3), each worked on its page [EXAMS p218–223, p230–235, p246–255, p266–271].

**Total unimodularity.** [[map2-2023-10-25#I.4|October 2023 MAP 2, question I.4]]: worked in section 4.

**Network simplex iterations (older open questions, 4–5 points).**

- November 2012, question 4.1: worked in [[l12-network-flows#Putting it together]].
- January 2014 re-do, question 4.1 (4 points): the 2012 graph, bounds and initial flow, with costs (1, 2) 9, (1, 3) 6, (2, 3) 9, (2, 4) 2, (3, 4) 8, (3, 5) 6, (4, 5) 3. Check optimality and do one iteration.

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p52]*
>
> **Answer:** not optimal; (1, 3) enters, (3, 4) leaves, $\Delta = 2$, cost $138 \to 132$ (handwritten).
>
> **Steps.** Same tree as in 2012, so $\pi = (0, -9, -3, -11, -14)$. Reduced costs: (1, 3) in $U$: $0 + 3 - 6 = -3$, violated; (2, 3) in $L$: $-9 + 3 - 9 = -15$, fine; (3, 5) in $U$: $-3 + 14 - 6 = 5$, fine. The cycle and rooms match 2012, so $\Delta = 2$ and (3, 4) leaves; the cost falls by $3 \times 2 = 6$.
>
> Claude: the handwritten answer writes $\bar c_{35} = 7$; it should be 5, with the same conclusion. One more pricing round shows the new flow is optimal.

- November 2013, question 4.1: same graph and flow, new costs; the answer is "already optimal" [EXAMS p39]. Claude: the typed answer uses cost 7 for arc (2, 3) where the picture shows 9; with 9, $\bar c_{23} = -3$ and the flow is still optimal.
- October 2014, question 4.1: a 6-node network where (2, 6) enters with $\Delta = 2$, its own capacity, so it jumps to its upper bound and the tree stays put; cost 407 → 373 [EXAMS p66].
- January 2015 re-do, question 4.1: one iteration starting from $\pi_1 = 5$, plus the primal LP (no official answer) [EXAMS p79].
- The network-flow exercise set repeats the 2013, January 2014 and October 2014 questions with answers [NFEX p13–15].

## Slide map

| Section | Slides and notes (PDF pages) |
|---|---|
| 1. A network with costs, bounds and supplies | W910 p7–9, p14, p19 · MCNFN p1 |
| 2. The model as a linear program | W910 p9–10, p13, p15–16 · MCNFN p2 |
| 3. Is this flow feasible? | W910 p9 · MCNFN p5–6 · EXR p7 |
| 4. Why the answer comes out in whole units | W910 p5–6, p9, p13 · MCNFN p1–2 |
| 5. The dual: potentials and reduced costs | W910 p10–12, p16, p19–20 · MCNFN p3–8 |
| 6. The network simplex method | W910 p11, p17–23 · MCNFN p4–12 |
| 7. One model, many problems | W910 p24–29 · MCNFN p2–3 |
| Putting it together | EXAMS p8–9 |
| Skipped (see What to skip) | W910 p6, p18 |
