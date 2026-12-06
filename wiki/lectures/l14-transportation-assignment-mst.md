---
title: "Chapter 14 · Transportation, assignment and spanning trees"
type: lecture
chapter: 14
sources: [W910, NFEX, EXR, EXAMS]
map: 2
tier: must
hours: 2.5
topics: []
tags: [lecture, network-flows, transportation, assignment, spanning-tree]
updated: 2026-12-05
---

> [!abstract] In this chapter
> Three classic network problems, each with its own hand method: transportation (Dantzig's multiplier method), assignment (the Hungarian algorithm) and the minimum spanning tree (Kruskal), plus the negative-cycle test for any min-cost flow. MAP 2: six of the eight MAP 2s from 2022 to 2025 asked an assignment or spanning-tree question worth 1.5–2.5 points. Time: about 2.5 hours.

## Before you start

- **[[l12-network-flows|Chapter 12]]:** potentials and reduced costs ([[l12-network-flows#5. The dual node potentials and reduced costs|section 5]]), the cycle-and-$\Delta$ pivot ([[l12-network-flows#6. The network simplex method|section 6]]), and transportation and assignment as special cases ([[l12-network-flows#7. One model, many problems|section 7]]). Dantzig's method is the network simplex drawn as a table.
- **[[l13-shortest-paths-and-max-flow#4. Maximum flow the residual network and Ford–Fulkerson|Chapter 13, section 4]]:** the residual network, which section 4 reuses with costs.
- **Kruskal's algorithm from TDT4120.** Section 5 only adds the course's notation and the MAP format.

## What you'll be able to do

- Write a transportation problem and its dual, and build a starting solution with the north-west corner rule.
- Do one iteration of Dantzig's method: multipliers $u_i, v_j$, reduced costs, the cycle, $\Delta$ and the new cost.
- Solve a 4×4 assignment problem with the Hungarian algorithm, and find its optimal value in a few minutes.
- Check a min-cost flow for optimality by looking for a negative cycle in its residual network.
- Give the cost of a minimum (or maximum) spanning tree with Kruskal's algorithm.

## 1. The transportation problem and a first solution

Three factories $o_1, o_2, o_3$ produce 20, 28 and 17 units a week. Three markets $d_1, d_2, d_3$ need 21, 25 and 19. Each factory–market pair has a cost per unit shipped. How much should each factory send to each market so that every market is served at the lowest total cost?

That's a **transportation problem**: ship goods from origins to destinations so that each origin sends exactly its supply and each destination receives exactly its demand, at minimum total cost. Here $20 + 28 + 17 = 65 = 21 + 25 + 19$. A problem whose total supply equals its total demand is **balanced**, and the course's method assumes it.

The data fit in one table. Each cell holds the cost per unit $c_{ij}$ from origin $i$ to destination $j$; supplies are on the right, demands at the bottom:

| | $d_1$ | $d_2$ | $d_3$ | Supply |
|---|---|---|---|---|
| $o_1$ | 7 | 5 | 4 | 20 |
| $o_2$ | 6 | 7 | 5 | 28 |
| $o_3$ | 9 | 3 | 8 | 17 |
| Demand | 21 | 25 | 19 | 65 |

```mermaid
flowchart LR
  o1(("o1<br/>20")) -->|7| d1(("d1<br/>21"))
  o1 -->|5| d2(("d2<br/>25"))
  o1 -->|4| d3(("d3<br/>19"))
  o2(("o2<br/>28")) -->|6| d1
  o2 -->|7| d2
  o2 -->|5| d3
  o3(("o3<br/>17")) -->|9| d1
  o3 -->|3| d2
  o3 -->|8| d3
```

### The model and its dual

Let $x_{ij}$ be the units shipped from origin $i$ to destination $j$. Each row of the table must add up to its supply, each column to its demand:

$$
\begin{aligned}
\min\ & 7x_{11} + 5x_{12} + 4x_{13} + 6x_{21} + 7x_{22} + 5x_{23} + 9x_{31} + 3x_{32} + 8x_{33} \\
\text{s.t.}\ & x_{11} + x_{12} + x_{13} = 20, \quad x_{21} + x_{22} + x_{23} = 28, \quad x_{31} + x_{32} + x_{33} = 17 && (u_1, u_2, u_3) \\
& x_{11} + x_{21} + x_{31} = 21, \quad x_{12} + x_{22} + x_{32} = 25, \quad x_{13} + x_{23} + x_{33} = 19 && (v_1, v_2, v_3) \\
& x_{ij} \ge 0
\end{aligned}
$$

It's Chapter 12's min-cost flow model with $b = $ supply at origins and $b = -$demand at destinations, so the LP answer comes out in whole units.

> [!warning] A slip in the slides
> The slide writes the demand constraints of $d_2$ and $d_3$ as row sums ($x_{21} + x_{22} + x_{23} = 25$, $x_{31} + x_{32} + x_{33} = 19$). A demand constraint adds a column, as above.

Each supply equation gets a dual variable $u_i$, each demand equation a dual variable $v_j$. Equations give free duals ([[l05-duality#2. Duals of any linear program|Chapter 5, section 2]]). Since $x_{ij}$ appears in one row and one column, its dual constraint is $u_i + v_j \le c_{ij}$:

$$
\max\ 20u_1 + 28u_2 + 17u_3 + 21v_1 + 25v_2 + 19v_3 \quad \text{s.t.}\quad u_i + v_j \le c_{ij} \text{ for every cell } (i, j), \quad u, v \text{ free}.
$$

In words: one dual constraint per cell, saying the two prices together never exceed that cell's cost.

One equation is redundant: add the three supply equations, subtract the first two demand equations, and the third demand equation is what's left. So a basic solution has $m + n - 1$ basic variables, where $m$ counts origins and $n$ destinations. Here that's 5 filled cells.

### A starting solution: the north-west corner rule

Dantzig's method starts from a basic feasible solution. The **north-west corner rule** builds one without looking at costs:

1. Start in the top-left cell.
2. Ship as much as you can there: the smaller of the row's remaining supply and the column's remaining demand.
3. If the row is used up, move down; if the column is full, move right.
4. Repeat until you've filled the bottom-right cell.

On the factory data: cell (1, 1) gets $\min(20, 21) = 20$, so row 1 is used up and you move down. Cell (2, 1) gets the 1 unit $d_1$ still needs; move right. Cell (2, 2) gets $\min(27, 25) = 25$; move right. Cell (2, 3) gets the 2 units left in row 2; move down. Cell (3, 3) gets 17, and everything is shipped.

| | $d_1$ | $d_2$ | $d_3$ | Supply |
|---|---|---|---|---|
| $o_1$ | 20 | | | 20 |
| $o_2$ | 1 | 25 | 2 | 28 |
| $o_3$ | | | 17 | 17 |
| Demand | 21 | 25 | 19 | |

Five filled cells, exactly $m + n - 1$: they're the basic variables, and the empty cells are non-basic at 0. The cost is $7 \cdot 20 + 6 \cdot 1 + 7 \cdot 25 + 5 \cdot 2 + 8 \cdot 17 = 140 + 6 + 175 + 10 + 136 = 467$.

If one step uses up a row and a column at once (before the last cell), you'd end with too few filled cells. Then step right or down and write a basic 0 there (Claude). That's a degenerate basic solution, as in [[l04-simplex-tableau|Chapter 4]].

**What just happened.** The rule guarantees a feasible start with the right number of basic cells, and nothing more: it ignores costs, so 467 is probably far from optimal. The usual confusion: a filled cell is *basic*, and you must have $m + n - 1$ of them, counting any basic 0.

> [!question]- Check yourself: north-west corner for supplies 400, 600, 500, demands 200, 300, 500, 500 and costs (40 60 80 80 / 60 80 60 70 / 50 70 60 80). Its cost, and is it degenerate?
> $x_{11} = 200$, $x_{12} = 200$, $x_{22} = 100$, $x_{23} = 500$, $x_{34} = 500$. At (2, 3), row 2 and column 3 run out together, so you need a basic 0 in (2, 4) or (3, 3) to reach $3 + 4 - 1 = 6$ basic cells: degenerate. Cost $8{,}000 + 12{,}000 + 8{,}000 + 30{,}000 + 40{,}000 = 98{,}000$ (Claude).

**How the MAP asks this:** the older open questions (2016–2019, 4–4.5 points) asked for the cost of a given or north-west corner solution, degeneracy, the number of basic variables, and the primal and dual models. The MAPs ask about the dual through statements (section 2).

*Sources: [W910 p49–52]*

## 2. Dantzig's method: multipliers, reduced costs and one cycle

Is the 467 plan the cheapest? If not, which empty cell should get flow, and how much? This is Chapter 12's network simplex, done on the table.

The duals $u_i$ and $v_j$, which the course calls **multipliers**, play the role of the potentials. On every basic cell the reduced cost is 0, so $u_i + v_j = c_{ij}$. On an empty cell, $\bar c_{ij} = u_i + v_j - c_{ij}$ is the saving per unit sent through that cell. Positive means it pays to use it.

> [!tip] Claude's take: why $\bar c_{ij}$ is the saving
> One unit in an empty cell forces $\pm 1$ changes around a loop of basic cells. Each basic cell's cost equals $u_i + v_j$, and in the loop's alternating sum every multiplier cancels except at the new cell. So the cost changes by $c_{ij} - (u_i + v_j) = -\bar c_{ij}$.

The method:

1. Start from a basic feasible solution with $m + n - 1$ basic cells.
2. Set $u_1 = 0$ and solve $u_i + v_j = c_{ij}$ on the basic cells, one unknown at a time.
3. For every empty cell, compute $\bar c_{ij} = u_i + v_j - c_{ij}$.
4. If every $\bar c_{ij} \le 0$, stop: optimal.
5. Otherwise the empty cell with the largest positive $\bar c_{ij}$ enters.
6. Find its cycle: move along the row to a basic cell, along that column to another basic cell, and so on, turning only at basic cells, until you're back. Mark the corners $+, -, +, -, \dots$, with $+$ at the entering cell.
7. $\Delta$ is the smallest flow on a $-$ corner, and that cell leaves. Add $\Delta$ on $+$ corners, subtract it on $-$ corners. The cost drops by $\bar c_{ij} \cdot \Delta$. Go to step 2.

You may fix $u_1 = 0$ because one equation is redundant: adding a constant to every $u_i$ and subtracting it from every $v_j$ leaves every $u_i + v_j$ unchanged. The sign convention matches Chapter 12, where an arc at its lower bound needed $\bar c_{ij} \le 0$; set $u_i = \pi_i$ and $v_j = -\pi_j$ and the formulas agree (Claude).

### Worked example: from 467 to the optimum

**Iteration 1.** With $u_1 = 0$: cell (1, 1) gives $v_1 = 7$; cell (2, 1) gives $u_2 = 6 - 7 = -1$; cell (2, 2) gives $v_2 = 7 + 1 = 8$; cell (2, 3) gives $v_3 = 5 + 1 = 6$; cell (3, 3) gives $u_3 = 8 - 6 = 2$.

The empty cells: $\bar c_{12} = 0 + 8 - 5 = 3$, $\bar c_{13} = 0 + 6 - 4 = 2$, $\bar c_{31} = 2 + 7 - 9 = 0$, $\bar c_{32} = 2 + 8 - 3 = 7$. The largest is 7, so $x_{32}$ enters. Basic cells show their flow, empty cells their $\bar c$:

| | $d_1$ ($v_1 = 7$) | $d_2$ ($v_2 = 8$) | $d_3$ ($v_3 = 6$) |
|---|---|---|---|
| $o_1$ ($u_1 = 0$) | $x = 20$ | $\bar c = 3$ | $\bar c = 2$ |
| $o_2$ ($u_2 = -1$) | $x = 1$ | $x = 25$ $(-)$ | $x = 2$ $(+)$ |
| $o_3$ ($u_3 = 2$) | $\bar c = 0$ | $\bar c = 7$ $(+)$ enters | $x = 17$ $(-)$ |

The cycle goes from (3, 2) up to (2, 2), across to (2, 3), down to (3, 3) and back. The $-$ corners hold 25 and 17, so $\Delta = 17$ and $x_{33}$ leaves. New flows: $x_{32} = 17$, $x_{22} = 8$, $x_{23} = 19$. The cost falls by $7 \cdot 17 = 119$ to 348; directly, $140 + 6 + 56 + 95 + 51 = 348$.

**Iterations 2 to 4** repeat the steps (Claude's run, since the course gives only the method):

| Iteration | $u$ | $v$ | Positive $\bar c$ | Enters | Cycle ($+, -, +, -$) | $\Delta$, leaves | Cost |
|---|---|---|---|---|---|---|---|
| 2 | $(0, -1, -5)$ | $(7, 8, 6)$ | $\bar c_{12} = 3$, $\bar c_{13} = 2$ | (1, 2) | (1, 2), (2, 2), (2, 1), (1, 1) | 8, (2, 2) | $348 - 24 = 324$ |
| 3 | $(0, -1, -2)$ | $(7, 5, 6)$ | $\bar c_{13} = 2$ | (1, 3) | (1, 3), (2, 3), (2, 1), (1, 1) | 12, (1, 1) | $324 - 24 = 300$ |
| 4 | $(0, 1, -2)$ | $(5, 5, 4)$ | none | | | | 300, optimal |

In iteration 4, $\bar c_{11} = -2$, $\bar c_{22} = -1$, $\bar c_{31} = -6$, $\bar c_{33} = -6$. The optimal plan is $x_{12} = 8$, $x_{13} = 12$, $x_{21} = 21$, $x_{23} = 7$, $x_{32} = 17$, costing $40 + 48 + 126 + 35 + 51 = 300$ (confirmed by brute force).

**What just happened.** Each iteration priced the empty cells, sent flow around one cycle and swapped one cell. The common slips: computing a multiplier from an *empty* cell, and a cycle that turns at an empty cell.

> [!question]- Check yourself: in the optimal table ($u = (0, 1, -2)$, $v = (5, 5, 4)$), for which costs $c_{33}$ would the plan stop being optimal?
> $\bar c_{33} = -2 + 4 - c_{33} = 2 - c_{33}$, which turns positive when $c_{33} < 2$ (Claude).

**How the MAP asks this:** the November 2023 re-do (1.5 points) asked why one multiplier can be fixed: one primal constraint is a linear combination of the others [EXAMS p253]. The February 2022 exam asked what the method rests on: duality. The older papers (2014–2017, 3.5–4.5 points) asked for full iterations, as in [[l14-transportation-assignment-mst#Putting it together]].

*Sources: [W910 p50–52], [EXAMS p253]*

## 3. The assignment problem and the Hungarian algorithm

Four jobs, four workers. Each worker does exactly one job, each job needs exactly one worker, and every pairing has a cost. Which pairing is cheapest?

That's the **assignment problem**: give each of $n$ agents exactly one of $n$ tasks, at minimum total cost $\sum c_{ij}$. It's a transportation problem with every supply and demand equal to 1, so the LP gives 0/1 answers ([[l12-network-flows#4. Why the answer comes out in whole units|Chapter 12, section 4]]). Dantzig's method would crawl through degenerate pivots here (Claude). The **Hungarian algorithm** works directly on the cost matrix instead.

### The idea: shifting a row changes nothing

Subtract 5 from every number in row 1. Every assignment uses exactly one cell of row 1, so every assignment gets exactly 5 cheaper, and the best one stays the best. Columns work the same way.

So keep subtracting until zeros appear. Zeros with no two in the same row or column are **independent zeros**. If you find $n$ of them, those cells cost 0 in the reduced matrix, and nothing beats 0 because every entry is $\ge 0$. So they're an optimal assignment, and their true cost is the total you subtracted.

### The method

1. **Reduce.** Subtract each row's minimum from its row, then each column's minimum from its column.
2. **Frame zeros.** Take the row with the fewest unmarked zeros, frame one of them ($\boxed{0}$) and cross out ($\cancel{0}$) the other zeros in its row and column. Repeat until every zero is framed or crossed. If $n$ are framed, stop: that's the optimal assignment.
3. **Cover with lines.** Tick every row without a framed zero. Tick every column with a crossed zero in a ticked row. Tick every row with a framed zero in a ticked column. Repeat until nothing new is ticked. Draw lines through the *unticked* rows and the *ticked* columns.
4. **Adjust.** Let $k$ be the smallest uncovered number. Subtract $k$ from every uncovered number, add $k$ to every number covered by *two* lines, and go back to step 2.

> [!warning] Read step 4 carefully
> The slide says to add $k$ "to the crossed elements". It means the elements crossed by two lines. The official 2014 answer below adds it only there.

> [!tip] Claude's take: why step 4 is allowed
> It's again row and column shifts: subtract $k$ from every ticked row and add $k$ to every ticked column. Uncovered numbers (ticked row, unticked column) lose $k$; intersections (unticked row, ticked column) gain $k$; the rest are unchanged. So the optimal assignment can't change.

### Worked example: the January 2014 re-do, question 2.1

Solve with the Hungarian algorithm (3 points):

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Row 1 | 14 | 5 | 8 | 7 |
| Row 2 | 2 | 12 | 6 | 5 |
| Row 3 | 7 | 8 | 3 | 9 |
| Row 4 | 2 | 4 | 6 | 10 |

**Step 1.** Row minima 5, 2, 3, 2. Then the column minima are 0, 0, 0, 2, so subtract 2 from column 4. Total subtracted: 14.

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Row 1 | 9 | 0 | 3 | 0 |
| Row 2 | 0 | 10 | 4 | 1 |
| Row 3 | 4 | 5 | 0 | 4 |
| Row 4 | 0 | 2 | 4 | 6 |

**Step 2.** Row 2 has one zero: frame (2, 1), cross (4, 1). Row 3: frame (3, 3). Row 4 has no unmarked zero left. Row 1 has two: frame (1, 4), as the official answer does, and cross (1, 2). Three framed zeros: not done.

**Step 3.** Tick row 4 (no frame). Its crossed zero is in column 1: tick column 1. Column 1's framed zero is in row 2: tick row 2. Row 2 has no crossed zero, so stop. Lines go through rows 1 and 3 and column 1.

**Step 4.** The uncovered numbers (rows 2 and 4, columns 2–4) are 10, 4, 1, 2, 4, 6, so $k = 1$. Subtract 1 from them and add 1 at the intersections (1, 1) and (3, 1). Then frame again: row 3 gives (3, 3); row 4 gives (4, 1), crossing (2, 1); row 2 is left with (2, 4), crossing (1, 4); row 1 gets (1, 2).

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Row 1 | 10 | $\boxed{0}$ | 3 | $\cancel{0}$ |
| Row 2 | $\cancel{0}$ | 9 | 3 | $\boxed{0}$ |
| Row 3 | 5 | 5 | $\boxed{0}$ | 4 |
| Row 4 | $\boxed{0}$ | 1 | 3 | 5 |

Four framed zeros: row 1 → column 2, row 2 → column 4, row 3 → column 3, row 4 → column 1. The original costs give $5 + 5 + 3 + 2 = 15$, the official answer [EXAMS p54].

**What just happened.** Three independent zeros weren't enough, so step 4 created a zero at (2, 4), where the fourth assignment needed one. The most common slip is adding $k$ to every covered number instead of only the doubly covered ones.

### The MAP version: just the optimal value

The MAP gives a 4×4 matrix and asks only for the optimal value.

> [!tip] Claude's take: the lower-bound shortcut
> After step 1 every entry is $\ge 0$, so every assignment costs at least the total you subtracted. If you can frame $n$ zeros straight away, that bound is the answer. It was in the October 2024, November 2023 re-do and November 2025 re-do questions. (The row and column minima form a feasible solution $u_i + v_j \le c_{ij}$ of the dual in section 1.)

November 2025 MAP 2 re-do, question 4 (2.5 points): rows (3, 6, 10, 7), (3, 3, 11, 4), (2, 4, 5, 5), (7, 2, 6, 12). Options 17, 14, 18, 23.

1. Row minima 3, 3, 2, 2 (total 10); then column minima 0, 0, 3, 1 (total 4). Bound: 14.
2. Reduced rows: (0, 3, 4, 3), (0, 0, 5, 0), (0, 2, 0, 2), (5, 0, 1, 9).
3. Row 1's only zero is (1, 1): frame it, cross (2, 1) and (3, 1). Row 4: frame (4, 2), cross (2, 2). Then (3, 3) and (2, 4). Four framed zeros.
4. Cost $3 + 4 + 5 + 2 = 14$, the bound: option (b), as on the official sheet [EXAMS p295, p297].

> [!question]- Check yourself: October 2024 MAP 2, question II.2. Rows (5, 2, 3, 8), (8, 6, 8, 15), (6, 6, 10, 16), (9, 4, 7, 8). Optimal value 28, 18, 23 or 29?
> 23, option (c), as ticked [EXAMS p268]. Row minima total $2 + 6 + 6 + 4 = 18$, column minima $0 + 0 + 1 + 4 = 5$, bound 23. Reduced rows (3, 0, 0, 2), (2, 0, 1, 5), (0, 0, 3, 6), (5, 0, 2, 0): frame (2, 2), then (1, 3), (3, 1), (4, 4). Cost $3 + 6 + 6 + 8 = 23$.

> [!question]- Check yourself: November 2024 re-do, question II.2. Subtracting each column's minimum (a) keeps the optimal assignment, (b) can change it, (c) guarantees a zero in every row and column, (d) lowers the optimal assignment's cost. Which?
> (a), as ticked [EXAMS p274]. (c) fails for rows. On (d) (Claude): the reduced matrix's optimum is lower, but the assignment's true cost isn't.

**How the MAP asks this:** "the optimal value is" with four options (2.5 points; October 2024, November 2023 re-do, November 2025 re-do), or a statement about the algorithm (November 2024 re-do, 2021 exam). The older papers (2012–2016, 3–4 points) asked for a full run like the 2014 one.

*Sources: [W910 p53–54], [EXAMS p54, p268, p274, p297]*

## 4. The negative-cycle algorithm: improve any flow by re-routing

You have a feasible flow in a min-cost flow network. Is it optimal? Chapter 12 answered with potentials and a spanning tree; this test needs no tree.

Give the residual network of Chapter 13 costs: a forward arc $(i, j)$ costs $c_{ij}$ (one more unit along it), a backward arc $(j, i)$ costs $-c_{ij}$ (one unit taken back saves $c_{ij}$). A cycle in this network is a re-routing that keeps every node balanced. If its costs add up to less than 0, pushing flow around it saves money.

The **negative-cycle algorithm**:

1. Start with a feasible flow and build its residual network with costs.
2. Find a cycle with negative total cost. If there's none, stop: the flow is optimal.
3. Let $\Delta$ be the smallest residual capacity on the cycle, and push $\Delta$ around it: forward arcs gain $\Delta$, the original arcs of backward arcs lose $\Delta$. The cost drops by $\Delta$ times the cycle's cost in absolute value.
4. Update the residual network and go back to step 2.

> [!warning] The same slip as in Ford–Fulkerson
> The course's pseudo-code sets $\Delta$ to the set $\{u_{ij} - x_{ij}\}$ over the cycle. It should be the minimum residual capacity, which for a backward arc is the flow minus the lower bound.

### Worked example: the December 2013 partial, question 2.1

Solve with a negative-cycle algorithm from the given flow (3 points). Node 1 supplies 4 units, node 4 demands 4.

| Arc | (1, 2) | (1, 3) | (2, 3) | (2, 4) | (3, 4) |
|---|---|---|---|---|---|
| Cost | 2 | 2 | 1 | 3 | 1 |
| Bounds | [0, 4] | [0, 2] | [0, 2] | [0, 3] | [0, 5] |
| Starting flow | 3 | 1 | 0 | 3 | 1 |

The starting cost is $6 + 2 + 0 + 9 + 1 = 18$. Its residual network, labelled "cost, residual capacity", with dotted backward arcs:

```mermaid
flowchart LR
  n1((1)) -->|"2, 1"| n2((2))
  n1 -->|"2, 1"| n3((3))
  n2 -->|"1, 2"| n3
  n3 -->|"1, 4"| n4((4))
  n2 -.->|"−2, 3"| n1
  n3 -.->|"−2, 1"| n1
  n4 -.->|"−3, 3"| n2
  n4 -.->|"−1, 1"| n3
```

**Iteration 1.** The cycle $2 \to 3 \to 4 \to 2$ costs $1 + 1 - 3 = -1$: send to node 4 via node 3 instead of directly. Capacities 2, 4, 3 give $\Delta = 2$. New flows $x_{23} = 2$, $x_{34} = 3$, $x_{24} = 1$; cost $18 - 2 = 16$.

**Iteration 2.** Now $2 \to 3$ is full (only $3 \to 2$ at $-1$ remains) and $2 \to 4$ appears at cost 3. The cycle $1 \to 3 \to 4 \to 2 \to 1$ costs $2 + 1 - 3 - 2 = -2$, with capacities 1, 2, 1, 3, so $\Delta = 1$. New flows $x_{13} = 2$, $x_{34} = 4$, $x_{24} = 0$, $x_{12} = 2$; cost $16 - 2 = 14$.

**Iteration 3.** The residual arcs are $1 \to 2$ (2), $2 \to 1$ ($-2$), $3 \to 1$ ($-2$), $3 \to 2$ ($-1$), $2 \to 4$ (3), $3 \to 4$ (1), $4 \to 3$ ($-1$). The cycles through three or more nodes, $2 \to 4 \to 3 \to 2$ (cost 1) and $2 \to 4 \to 3 \to 1 \to 2$ (cost 2), aren't negative. So the flow is optimal at 14, matching the official answer [EXAMS p41–42]. Sanity check: 2 units take the cheapest route $1 \to 3 \to 4$ (cost 3, arc (1, 3) is then full), and 2 take $1 \to 2 \to 3 \to 4$ (cost 4).

**What just happened.** Each negative cycle was a cheaper way to route part of the same flow; when none is left, the flow is optimal (Claude: the standard theorem behind the course's loop). In iteration 1 the cycle $1 \to 3 \to 4 \to 2 \to 1$ was also negative, and any negative cycle is a valid choice. An arc with its own backward copy isn't a useful cycle: it always costs 0.

> [!question]- Check yourself: what does the dotted arc $4 \to 2$ labelled "−3, 3" mean?
> Arc (2, 4) carries 3 units at cost 3. Taking units back saves 3 each, up to all 3 units. That saving is what made both negative cycles possible.

**How the MAP asks this:** not since 2016. The older papers (2013–2016, 3–5 points) asked for a run like this, or an optimality check "by network simplex or negative cycle". Learn it last.

*Sources: [W910 p55–56], [EXAMS p41–42]*

## 5. Kruskal's algorithm for the minimum spanning tree

You must connect five towns with fibre cable. Each possible link $\{i, j\}$ has a cost and works both ways (an undirected edge). Which links connect every town at the lowest total cost?

A **spanning tree** is a set of edges that connects all the nodes without a cycle; on $m$ nodes it has $m - 1$ edges. A **minimum spanning tree (MST)** is one with the smallest total cost. You know Kruskal from TDT4120; the course writes it with a sorted list $L$ and a tree $T$:

1. Sort the edges by non-decreasing cost into $L$. Start with $T$ empty.
2. Take the first edge of $L$ and remove it from $L$.
3. Add it to $T$ unless it forms a cycle with $T$; then discard it.
4. Repeat until $T$ has $m - 1$ edges.

### Worked example: the course's network

```mermaid
flowchart LR
  n1((1)) ---|3| n2((2))
  n1 ---|2| n3((3))
  n2 ---|5| n3
  n2 ---|9| n4((4))
  n3 ---|10| n4
  n3 ---|7| n5((5))
  n4 ---|4| n5
```

| Step | Edge, cost | Cycle with $T$? | $T$ after the step |
|---|---|---|---|
| 1 | {1, 3}, 2 | no | {1, 3} |
| 2 | {1, 2}, 3 | no | {1, 3}, {1, 2} |
| 3 | {4, 5}, 4 | no | {1, 3}, {1, 2}, {4, 5} |
| 4 | {2, 3}, 5 | yes: 1–2–3 | discarded |
| 5 | {3, 5}, 7 | no | {1, 3}, {1, 2}, {4, 5}, {3, 5} |

$T$ has $5 - 1 = 4$ edges, so stop: cost $2 + 3 + 4 + 7 = 16$. The two dearest edges are never looked at.

### Worked example: the October 2025 MAP 2, question 4

The cost of the minimum spanning tree (2 points)? Options 13, 20, 19, 21.

```mermaid
flowchart LR
  n1((1)) ---|4| n2((2))
  n1 ---|7| n3((3))
  n2 ---|7| n3
  n2 ---|2| n4((4))
  n2 ---|10| n5((5))
  n3 ---|8| n5
  n4 ---|10| n5
  n4 ---|3| n6((6))
  n4 ---|6| n7((7))
  n6 ---|2| n7
  n5 ---|2| n7
```

Seven nodes need 6 edges:

1. The three edges of cost 2, {2, 4}, {5, 7}, {6, 7}: add all three.
2. {4, 6}, cost 3, joins {2, 4} to {5, 6, 7}: add. {1, 2}, cost 4: add.
3. {4, 7}, cost 6: 4 and 7 are already joined through 6. Discard.
4. {1, 3}, cost 7: add. Six edges, stop.

Cost $2 + 2 + 2 + 3 + 4 + 7 = 20$, option (b), as on the official sheet [EXAMS p283, p285]. Edges {1, 3} and {2, 3} both cost 7: whichever comes first enters and the other closes 1–2–3. The tree differs, the cost doesn't.

**What just happened.** Kruskal never undoes a choice, and stopping at $m - 1$ edges spares you the expensive ones. Don't confuse the MST with Dijkstra's shortest-path tree, which minimises each node's distance from the start, not the total edge cost (Claude).

> [!question]- Check yourself: October 2022 MAP 2, II.3. Edges {1, 2} 1, {1, 4} 1, {2, 4} 2, {2, 3} 4, {2, 5} 10, {4, 5} 10, {3, 5} 14. MST cost 13, 20, 8 or 16?
> 16, option (d), as ticked [EXAMS p221]: {1, 2}, {1, 4}, skip {2, 4}, then {2, 3} and one edge of cost 10. $1 + 1 + 4 + 10 = 16$.

> [!question]- Check yourself: the same paper (II.4) asked how to adapt Kruskal to a *maximum* spanning tree. What changes, and what's it for the course's network?
> Sort by non-increasing cost, same cycle rule, as in the handwritten answer [EXAMS p218–223]. Course network: {3, 4} 10, {2, 4} 9, {3, 5} 7 enter; {2, 3} and {4, 5} close cycles; {1, 2} 3 enters. Cost 29 (Claude).

**How the MAP asks this:** "the cost of the optimal solution is" with four options (October 2022 and October 2025, 2–2.5 points), once a written answer on the maximum version. The January 2013 final also asked for the binary MST model from [[l07-building-milp-models#9. The rest of the catalogue|Chapter 7]].

*Sources: [W910 p57–60], [EXAMS p221, p285]*

## Putting it together

The January 2014 re-do, question 2.2 (3.5 points), chains sections 1 and 2. Solve this transportation problem with Dantzig's method from $x_{11} = 200$, $x_{12} = 200$, $x_{23} = 500$, $x_{24} = 100$, $x_{32} = 100$, $x_{34} = 400$. Supplies and demands are that solution's row and column sums: 400, 600, 500 and 200, 300, 500, 500.

| | $d_1$ | $d_2$ | $d_3$ | $d_4$ |
|---|---|---|---|---|
| $o_1$ | 40 | 60 | 80 | 80 |
| $o_2$ | 60 | 80 | 60 | 70 |
| $o_3$ | 50 | 70 | 60 | 80 |

Try it on paper first.

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p55]*
>
> **Answer (handwritten):** $x_{33}$ enters, $x_{34}$ leaves, and the next solution is optimal.
>
> **Start.** $3 + 4 - 1 = 6$ basic cells, the six given. Cost $8{,}000 + 12{,}000 + 30{,}000 + 7{,}000 + 7{,}000 + 32{,}000 = 96{,}000$.
>
> **Multipliers.** $u_1 = 0$, so $v_1 = 40$, $v_2 = 60$. Cell (3, 2): $u_3 = 10$. Cell (3, 4): $v_4 = 70$. Cell (2, 4): $u_2 = 0$. Cell (2, 3): $v_3 = 60$.
>
> **Reduced costs.** $\bar c_{13} = -20$, $\bar c_{14} = -10$, $\bar c_{21} = -20$, $\bar c_{22} = -20$, $\bar c_{31} = 0$, $\bar c_{33} = 10 + 60 - 60 = 10$. Only $x_{33}$ has $\bar c > 0$, so it enters.
>
> **Cycle.** (3, 3) $+$, (3, 4) $-$, (2, 4) $+$, (2, 3) $-$. The $-$ corners hold 400 and 500: $\Delta = 400$, $x_{34}$ leaves. Now $x_{33} = 400$, $x_{24} = 500$, $x_{23} = 100$, and the cost is $96{,}000 - 10 \cdot 400 = 92{,}000$.
>
> **Second pricing.** $u = (0, 10, 10)$, $v = (40, 60, 50, 60)$: $\bar c_{13} = -30$, $\bar c_{14} = -20$, $\bar c_{21} = -10$, $\bar c_{22} = -10$, $\bar c_{31} = 0$, $\bar c_{34} = -10$. All $\le 0$: optimal.
>
> Claude: the handwritten costs read 222,000 and 218,000. Comments added to the scanned PDF correct them to 96,000 and 92,000, which the arithmetic (and a brute-force check) confirms. The final $\bar c_{31} = 0$ means a second optimal plan exists.

*Sources: [EXAMS p55]*

## Key takeaways

- A transportation problem is a balanced min-cost flow from origins to destinations. A basic solution has $m + n - 1$ basic cells because one equation is redundant; the north-west corner rule gives a first one.
- Dantzig's method: $u_1 = 0$, $u_i + v_j = c_{ij}$ on basic cells, $\bar c_{ij} = u_i + v_j - c_{ij}$ on empty ones. Optimal when all $\bar c_{ij} \le 0$; otherwise the largest enters and $\Delta$ is the smallest flow on a $-$ corner of its cycle.
- The multipliers are the free duals of the supply and demand equations; one can be fixed because one equation is redundant.
- Shifting a row or column of an assignment matrix never changes the optimal assignment. The Hungarian algorithm reduces, frames $n$ independent zeros, or covers with lines and shifts again.
- For the MAP's "optimal value": the sum of row and column minima is a lower bound, and the answer whenever $n$ zeros can be framed.
- A flow is optimal when its residual network (forward $+c_{ij}$, backward $-c_{ij}$) has no negative cycle.
- Kruskal: cheapest edge first, skip cycles, stop at $m - 1$ edges; for a maximum spanning tree, sort the other way.

## Words to know

| Term | Meaning |
|---|---|
| transportation problem | Ship from origins to destinations so each origin sends its supply and each destination gets its demand, at minimum cost |
| balanced | Total supply equals total demand |
| north-west corner rule | Fill cells from the top-left, as much as possible each time, moving down when a row is used up and right when a column is full |
| multipliers | The dual variables $u_i$ (origins) and $v_j$ (destinations) of Dantzig's method; $u_i + v_j = c_{ij}$ on basic cells |
| assignment problem | Give each of $n$ agents one of $n$ tasks at minimum total cost; transportation with all supplies and demands 1 |
| Hungarian algorithm | Reduce rows and columns, frame independent zeros, cover with lines and shift until $n$ independent zeros exist |
| independent zeros | Zeros of the reduced matrix with no two in the same row or column |
| negative-cycle algorithm | Push flow around negative cycles of the residual network (forward cost $c_{ij}$, backward $-c_{ij}$) until none is left |
| spanning tree | A set of edges joining all $m$ nodes without a cycle; it has $m - 1$ edges |
| minimum spanning tree (MST) | A spanning tree with the smallest total edge cost |

## What to skip

- **Pseudo-code:** know the steps of the negative-cycle and Kruskal algorithms, not the notation.
- **Solving the transportation dual:** write it down and use its $u_i, v_j$; never solve it as an LP.
- **Unsolved course examples:** the 3×3 assignment (optimum 13: $w_1 \to m_3$, $w_2 \to m_1$, $w_3 \to m_2$, Claude) and the min-cost flow drawn for the negative-cycle algorithm. The past questions above are better practice.
- **Other starting rules and union–find:** least-cost and Vogel starts aren't in the course (Claude); cycle detection is TDT4120 material.

## Practice

**Assignment, optimal value (MAP 2, 2.5 points).** [[map2-redo-2025-11-05#Q4|November 2025 re-do Q4]] (section 3); [[map2-2024-10-22#II.2|October 2024 II.2]] (check in section 3); [[map2-redo-2023-11-06#I.3|November 2023 re-do I.3]], below.

> [!success]- November 2023 re-do, I.3: rows (9, 11, 14, 11), (6, 15, 13, 13), (12, 13, 6, 8), (8, 7, 10, 9); options 34, 26, 30, 38
>
> *Source: [EXAMS p253]*
>
> **(c) 30.** Row minima total 28, column minima $0 + 0 + 0 + 2$, bound 30. Reduced rows (0, 2, 5, 0), (0, 9, 7, 5), (6, 7, 0, 0), (1, 0, 3, 0): frame (2, 1), (1, 4), (3, 3), (4, 2). Cost $11 + 6 + 6 + 7 = 30$ (Claude).

**Hungarian, statements and full runs.**

- [[map2-redo-2024-11-06#II.2|November 2024 re-do II.2]] (section 3); [[final-2021-11-25#III.2|2021 exam III.2]]: at most one framed zero per row and column [EXAMS p198–203].
- December 2012 partial 2.1: rows (90, 75, 75, 80), (35, 85, 55, 65), (125, 95, 90, 105), (45, 110, 95, 115). Typed answer (1, 2), (2, 4), (3, 3), (4, 1), cost 275, after two rounds of step 4 [EXAMS p11]. Claude: (1, 4), (2, 3), (3, 2), (4, 1) also costs 275.
- Handwritten runs: December 2014 partial 2.2 (cost 30), January 2016 re-do 2.2 (680), December 2016 partial 2.1 (222). January 2015 re-do 2.2 is unbalanced, with no official answer (Claude: add a dummy column of zeros, and a big cost $M$ for the forbidden pairing) [EXAMS p67–72, p81–88, p108–115, p122–127].

**Transportation.** January 2014 re-do 2.2: [[l14-transportation-assignment-mst#Putting it together]]. One Dantzig iteration from a given solution: December 2016 partial 2.2, January 2017 re-do 2.2; with a forbidden route at cost $M$, a north-west corner start and degeneracy: December 2017 partial 2.2 [EXAMS p122–132, p143–149]. Primal and dual models: December 2019 partial 1.1 (transportation), January 2020 re-do 1.1 (assignment) [EXAMS p169–174, p181–185]. Statements: [[map2-redo-2023-11-06#I.4|November 2023 re-do I.4]] (section 2), [[final-2022-02-23#III.2|February 2022 exam III.2]] [EXAMS p204–211].

**Negative cycles (older papers).** December 2013 partial 2.1 (section 4). December 2014 partial 2.1: first cycle $(6, 3), (3, 2), (2, 6)$ of cost $-17$, $\Delta = 2$, cost 407 → 373 [EXAMS p67–72]. January 2016 re-do 2.1: not optimal, cycle $(4, 2), (2, 3), (3, 4)$ of cost $-7$ [EXAMS p108–115].

**Minimum spanning tree.** [[map2-2025-10-20#Q4|October 2025 Q4]] (section 5); [[map2-2022-10-31#II.3|October 2022]] II.3–II.4 (checks in section 5).

**Older minimum spanning tree questions.** January 2013 final A4.1: edges {1, 2} 1, {1, 3} 1, {2, 3} 1, {2, 4} 2, {3, 4} 8, {3, 5} 9, {4, 5} 4; typed answer {1, 2}, {1, 3}, {2, 4}, {4, 5}, cost 8, plus the binary model [NFEX p8]. Claude: its triangle constraint printed as $x_{35} + x_{35} + x_{45} \le 2$ should read $x_{34} + x_{35} + x_{45} \le 2$. [[final-2021-11-25#III.3|2021 exam III.3]]: Kruskal solves the MST [EXAMS p198–203]. Exercise 10 of the sheet: three MST instances, no solutions [EXR p6].

## Slide map

| Section | Slides and notes (PDF pages) |
|---|---|
| 1. The transportation problem | W910 p49–51 |
| 2. Dantzig's method | W910 p50–52 |
| 3. The Hungarian algorithm | W910 p53–54 |
| 4. The negative-cycle algorithm | W910 p55–56 · EXAMS p41–42 |
| 5. Kruskal's algorithm | W910 p57–60 · NFEX p8 |
| Putting it together | EXAMS p55 |
