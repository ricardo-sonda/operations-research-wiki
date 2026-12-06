---
title: "Chapter 13 · Shortest paths and maximum flow"
type: lecture
chapter: 13
sources: [W910, NFEX, EXR, EXAMS]
map: 2
tier: must
hours: 2.5
topics: []
tags: [lecture, network-flows, shortest-path, max-flow]
updated: 2026-12-05
---

> [!abstract] In this chapter
> Two special cases of Chapter 12's network model, each with its own fast algorithm: shortest paths (Dijkstra, Bellman–Ford) and maximum flow (Ford–Fulkerson, minimum cut). You know the algorithms from TDT4120, so this chapter teaches the course's notation and the exact MAP formats. MAP 2: every MAP 2 from 2022 to 2025 had a shortest-path question, and five of the eight had a max-flow or min-cut question. Time: about 2.5 hours.

## Before you start

- **[[l12-network-flows|Chapter 12]]:** the network notation (arcs $(i, j)$, costs $c_{ij}$, bounds $[l_{ij}, u_{ij}]$, flows $x_{ij}$) and [[l12-network-flows#7. One model, many problems|section 7]], which writes shortest path and max flow as special cases of the minimum cost flow model. That's why both have whole-number answers.
- **Graph algorithms from TDT4120:** Dijkstra, Bellman–Ford and Ford–Fulkerson. Nothing here is new as an algorithm; what's new is how the course writes it down and asks about it.

## What you'll be able to do

- Run Dijkstra by hand and give the label $[\text{pred}(i), d(i)]$ of any node.
- Run Bellman–Ford with a fixed arc order, and say what negative arcs and negative cycles do to each algorithm.
- Find the values of an arc cost for which the shortest path stays the same.
- Build a residual network and run Ford–Fulkerson to a maximum flow.
- Name the arcs of the minimum cut and give its value.

## 1. Dijkstra: labels that become permanent

A courier leaves depot 1 every morning and wants the cheapest route to each of five drop-off points. The roads are one-way and each has a cost. You know Dijkstra's answer to this. The course only adds a way of writing the work down, and that's what the MAP grades.

Every node $i$ carries a **label** $[\text{pred}(i), d(i)]$. Here $d(i)$ is the cost of the best route to $i$ found so far, and $\text{pred}(i)$ is the node just before $i$ on that route. A node nobody has reached yet has the label $[-, \infty]$, and the start node $s$ has $[-, 0]$. Reading the labels backwards gives the route itself: if node 6 has $[4, 11]$, the best route reaches 6 from 4 at total cost 11, and node 4's label tells you where it came from.

A label is either temporary or permanent. A **temporary label** may still improve. A **permanent label** is final: its $d(i)$ is the true shortest distance from $s$. Dijkstra is a **label-setting algorithm**, because it makes exactly one label permanent per iteration.

The method, for costs $c_{ij} \ge 0$:

1. Give $s$ the label $[-, 0]$ and every other node $[-, \infty]$. All labels are temporary.
2. Among the temporary labels, pick the one with the smallest $d$. Make it permanent and call its node $i$.
3. Scan every arc $(i, j)$ that leads to a node $j$ with a temporary label. If $d(i) + c_{ij} < d(j)$, the route through $i$ is cheaper, so relabel $j$ as $[i, d(i) + c_{ij}]$.
4. Repeat steps 2–3 until every label is permanent.

> [!note] Filling in the blanks
> The course's pseudo-code leaves the scan and the test of step 3 blank. Steps 2–3 above are Claude's completion in standard form. Note the strict "<": a route that only ties the current one doesn't replace it.

### Worked example: the October 2025 MAP 2, question 1

Find the label of node 6, starting from node 1, in this network (2.5 points):

```mermaid
flowchart LR
  n1((1)) -->|7| n2((2))
  n1 -->|2| n3((3))
  n3 -->|5| n2
  n5((5)) -->|2| n2
  n2 -->|2| n4((4))
  n3 -->|2| n5
  n4 -->|2| n5
  n4 -->|3| n6((6))
  n5 -->|8| n6
```

Each row shows the labels after one iteration. A boxed label is permanent.

| Iteration | Made permanent | Node 2 | Node 3 | Node 4 | Node 5 | Node 6 |
|---|---|---|---|---|---|---|
| start | (none) | $[-, \infty]$ | $[-, \infty]$ | $[-, \infty]$ | $[-, \infty]$ | $[-, \infty]$ |
| 1 | 1, $d = 0$ | $[1, 7]$ | $[1, 2]$ | $[-, \infty]$ | $[-, \infty]$ | $[-, \infty]$ |
| 2 | 3, $d = 2$ | $[1, 7]$ | $\boxed{[1, 2]}$ | $[-, \infty]$ | $[3, 4]$ | $[-, \infty]$ |
| 3 | 5, $d = 4$ | $[5, 6]$ | $\boxed{[1, 2]}$ | $[-, \infty]$ | $\boxed{[3, 4]}$ | $[5, 12]$ |
| 4 | 2, $d = 6$ | $\boxed{[5, 6]}$ | $\boxed{[1, 2]}$ | $[2, 8]$ | $\boxed{[3, 4]}$ | $[5, 12]$ |
| 5 | 4, $d = 8$ | $\boxed{[5, 6]}$ | $\boxed{[1, 2]}$ | $\boxed{[2, 8]}$ | $\boxed{[3, 4]}$ | $[4, 11]$ |
| 6 | 6, $d = 11$ | $\boxed{[5, 6]}$ | $\boxed{[1, 2]}$ | $\boxed{[2, 8]}$ | $\boxed{[3, 4]}$ | $\boxed{[4, 11]}$ |

Step by step:

1. Node 1 is permanent with $d = 0$. Arc (1, 2) gives $0 + 7 = 7$ and arc (1, 3) gives $0 + 2 = 2$.
2. The smallest temporary $d$ is node 3's 2. Arc (3, 2) gives $2 + 5 = 7$, which only ties node 2's 7, so node 2 keeps $[1, 7]$. Arc (3, 5) gives $2 + 2 = 4$.
3. Node 5 ($d = 4$) is next. Arc (5, 2) gives $4 + 2 = 6 < 7$, so node 2 is relabelled $[5, 6]$. Arc (5, 6) gives $4 + 8 = 12$.
4. Node 2 ($d = 6$) is next. Arc (2, 4) gives $6 + 2 = 8$.
5. Node 4 ($d = 8$) is next. Arc (4, 5) leads to a permanent node, so skip it. Arc (4, 6) gives $8 + 3 = 11 < 12$, so node 6 becomes $[4, 11]$.
6. Node 6 is the last one; it's permanent with $[4, 11]$.

The answer is $[4, 11]$, option (d), which matches the official answer [EXAMS p283–284]. Reading back: $6 \leftarrow 4 \leftarrow 2 \leftarrow 5 \leftarrow 3 \leftarrow 1$, so the route is $1 \to 3 \to 5 \to 2 \to 4 \to 6$, costing $2 + 2 + 2 + 2 + 3 = 11$.

**What just happened.** Node 2 started with the direct arc's 7 and was corrected to 6 by a detour through 3 and 5. That's why you can't stop at the first label a node gets: only the permanent label counts. The most common slip is making a node permanent in the wrong order. Always pick the smallest temporary $d$, not the node you scanned last.

> [!warning] Ties: two correct labels
> If two routes to a node cost the same, both predecessors are correct. In the October 2024 MAP 2, node 6 could be reached at cost 9 from node 4 or from node 5. The official answer ticked $[4, 9]$ and also marked $[5, 9]$ as correct [EXAMS p268]. With the strict "<" rule you'd keep whichever you found first.

> [!question]- Check yourself: in the network with arcs (1, 2) cost 7, (1, 3) 8, (2, 3) 5, (2, 4) 9, (3, 4) 6, (3, 5) 5, (4, 5) 4, what are the final labels of nodes 4 and 5?
> Node 4: $[3, 14]$, node 5: $[3, 13]$. Node 2 ($d = 7$) is made permanent first and gives node 4 the label $[2, 16]$. Then node 3 ($d = 8$) improves node 4 to $8 + 6 = 14$ and gives node 5 $8 + 5 = 13$. Node 5 is made permanent before node 4 ($13 < 14$), and arc (4, 5) can't improve it. This is the shortest-path network of the course, the same graph as Chapter 12's running example.

**How the MAP asks this:** "which is the label of node 6?", 2.5 points, four options that mix two candidate predecessors with a few distances. It was asked in seven of the eight MAP 2s from 2022 to 2025, always on a small six-node network. Work out $d(6)$ first: it usually rules out two options at once.

*Sources: [W910 p36, p39–40], [EXAMS p268, p283–284]*

## 2. Bellman–Ford: labels that stay temporary until the end

Dijkstra trusts a label the moment it becomes permanent. That's only safe if no arc has a negative cost. Here's the problem in three nodes (Claude's example): arcs (1, 2) cost 2, (1, 3) cost 3 and (3, 2) cost $-2$. Dijkstra makes node 2 permanent at $d = 2$ before it looks at node 3. Then the route $1 \to 3 \to 2$ costs $3 - 2 = 1$, but node 2's label is already final, so Dijkstra reports 2. That's wrong.

A **label-correcting algorithm** never declares a label final early. Every label stays temporary and can be corrected until the very end, when all of them become permanent at once. Bellman–Ford is the course's label-correcting algorithm, and it handles negative arcs.

The method, in the form the course's exam answers use:

1. Give $s$ the label $[-, 0]$ and every other node $[-, \infty]$.
2. Fix an order of the arcs. Any order works; you keep it for the whole run.
3. Go through the arcs in that order. For each arc $(i, j)$, if $d(i) + c_{ij} < d(j)$, relabel $j$ as $[i, d(i) + c_{ij}]$. One full sweep of the list is a pass.
4. Repeat passes until a whole pass changes nothing. Then every label is permanent.

With $m$ nodes, a shortest path uses at most $m - 1$ arcs, so at most $m - 1$ passes can change something; the course's pseudo-code loops $m - 1$ times for that reason. It omits negative-cycle detection, but the test is simple (Claude): if pass $m$ still changes a label, the network has a negative cycle.

### Worked example: the January 2020 re-do, question 2.2

Find the shortest paths from node 1 to all other nodes with Bellman–Ford (4 points). The arcs:

| Arc | (1, 2) | (1, 3) | (2, 3) | (2, 4) | (2, 6) | (3, 4) | (4, 5) | (4, 6) | (5, 3) | (5, 6) |
|---|---|---|---|---|---|---|---|---|---|---|
| Cost | 8 | 16 | 4 | 10 | 11 | 14 | 8 | 20 | 4 | 8 |

The official answer used this order, with the arcs out of node 1 last. A ✓ means the arc changed a label in that pass.

| Arc, in the chosen order | Pass 1 | Pass 2 | Pass 3 |
|---|---|---|---|
| (4, 6) | ✗ ($d(4) = \infty$) | ✗ ($d(4) = \infty$ still) | ✗ |
| (2, 4) | ✗ | ✓ node 4: $[2, 18]$ | ✗ |
| (4, 5) | ✗ | ✓ node 5: $[4, 26]$ | ✗ |
| (5, 6) | ✗ | ✓ node 6: $[5, 34]$ | ✗ |
| (2, 6) | ✗ | ✓ node 6: $[2, 19]$ | ✗ |
| (2, 3) | ✗ | ✓ node 3: $[2, 12]$ | ✗ |
| (5, 3) | ✗ | ✗ ($26 + 4 > 12$) | ✗ |
| (3, 4) | ✗ | ✗ ($12 + 14 > 18$) | ✗ |
| (1, 2) | ✓ node 2: $[1, 8]$ | ✗ | ✗ |
| (1, 3) | ✓ node 3: $[1, 16]$ | ✗ | ✗ |

Pass 1 does almost nothing, because the arcs out of node 1 come last. Pass 2 does the real work. Notice that node 6 is corrected twice in the same pass: $[5, 34]$, then $[2, 19]$. Pass 3 changes nothing, so you stop. The final labels are 1 $[-, 0]$, 2 $[1, 8]$, 3 $[2, 12]$, 4 $[2, 18]$, 5 $[4, 26]$ and 6 $[2, 19]$, which match the handwritten answer [EXAMS p182].

### Negative cycles

A **negative cycle** is a cycle whose costs add up to less than zero. Add an arc (2, 3) with cost 1 to the three-node example: the cycle $2 \to 3 \to 2$ costs $1 - 2 = -1$. Every extra lap makes a route cheaper, so there is no shortest path, and the problem can become unbounded. Bellman–Ford notices: with the arcs in the order (1, 2), (1, 3), (3, 2), (2, 3), pass 3 (that's pass $m$) still lowers $d(2)$ from 0 to $-1$ (Claude). Dijkstra never notices, because it doesn't revisit permanent labels.

**What just happened.** Bellman–Ford trades speed for safety: it sweeps every arc again and again instead of trusting one label per iteration. The arc order changes how many passes you need, never the final distances. The usual confusion: Bellman–Ford handles negative *arcs*, but no algorithm can give a shortest path through a negative *cycle*; it can only detect one.

> [!question]- Check yourself: in a shortest-path problem, a cycle with negative cost (a) is detected by Bellman–Ford, (b) is detected by Dijkstra, (c) may make the problem unbounded, (d) never makes the problem unbounded. Which are true?
> (a) and (c), as ticked in the October 2024 MAP 2, question II.4 (1.5 points) [EXAMS p269]. Dijkstra assumes non-negative costs, so it can't detect anything.

**How the MAP asks this:** in recent MAPs, as statements to tick (October 2024 II.4, above). The 2018 and 2020 re-dos asked for a full run by hand, 3.5–4 points, with the arc-order table as the official answer.

*Sources: [W910 p36, p41], [EXAMS p182, p269]*

## 3. Will the shortest path survive a change?

Sometimes the question isn't the path itself but how robust it is: "for which costs of this arc does the answer stay the same?" The November 2025 MAP 2 re-do asked it as an open question (2 points).

The idea is a contest between two routes. The best route *without* the arc has a fixed cost. The best route *through* the arc has a cost that depends on the unknown $c$. The answer survives as long as the second route is no cheaper than the first.

1. Delete the arc and find the shortest path and its cost $D_0$.
2. Find the cheapest route that uses the arc, as an expression in $c$: shortest distance to the arc's tail, plus $c$, plus shortest distance from its head to the end.
3. The path is unchanged when that expression is $\ge D_0$. Solve for $c$.

### Worked example: the November 2025 MAP 2 re-do, question 2

From node 1 to node 5, with arcs (1, 2) cost 6, (1, 3) 2, (3, 2) 5, (2, 4) 2, (3, 4) $c$, (3, 5) 7, (4, 5) 4. For which $c$ does removing arc (3, 4) leave the shortest path unchanged?

| Route from 1 to 5 | Cost | Uses (3, 4)? |
|---|---|---|
| $1 \to 3 \to 5$ | $2 + 7 = 9$ | no |
| $1 \to 2 \to 4 \to 5$ | $6 + 2 + 4 = 12$ | no |
| $1 \to 3 \to 2 \to 4 \to 5$ | $2 + 5 + 2 + 4 = 13$ | no |
| $1 \to 3 \to 4 \to 5$ | $2 + c + 4 = 6 + c$ | yes |

1. Without (3, 4), the best route is $1 \to 3 \to 5$, so $D_0 = 9$.
2. The only route through (3, 4) costs $6 + c$.
3. Unchanged when $6 + c \ge 9$, that is $c \ge 3$.

That's the official answer, $c \ge 3$ [EXAMS p296]. At exactly $c = 3$ both routes cost 9, so $1 \to 3 \to 5$ is still *a* shortest path.

**What just happened.** You never ran an algorithm with a symbol in it. You split the routes into "without the arc" (a number) and "with the arc" (a formula in $c$) and compared. On a five-node MAP network, listing the routes is quicker than labelling.

> [!question]- Check yourself: in the same network with $c = 1$, what is the label of node 5?
> $[4, 7]$. Node 4 gets $d = \min(6 + 2, 2 + 1) = 3$ from node 3, and then node 5 gets $\min(2 + 7, 3 + 4) = 7$ from node 4. Since $1 < 3$, the path changes, as the rule above predicts.

**How the MAP asks this:** a short written answer with a justification, as in the November 2025 re-do. Exercise 7 of the exercise sheet asks the same kind of question: is a given arc needed, and what happens if its cost turns negative enough to make a cycle negative?

*Sources: [EXAMS p296], [EXR p4]*

## 4. Maximum flow: the residual network and Ford–Fulkerson

Now the arcs are pipes. Each arc $(i, j)$ has bounds $[l_{ij}, u_{ij}]$, and the course writes the current flow next to them: "$[0, 5]\ 3$" means capacity 5 and 3 units flowing. How much can you send from the source $s$ to the sink $t$ in total? Costs play no role.

You know the plan from TDT4120: find a path with spare room, push flow along it, repeat. The course keeps track of the spare room in a second network. The **residual network** has, for each arc $(i, j)$ with flow $x_{ij}$, up to two arcs:

- a forward arc $(i, j)$ with capacity $u_{ij} - x_{ij}$: how much more you can push;
- a backward arc $(j, i)$ with capacity $x_{ij} - l_{ij}$: how much of the current flow you can take back.

The capacity of an arc in the residual network is its **residual capacity**. Arcs with residual capacity 0 are left out. (The forward arc also carries cost $c_{ij}$ and the backward arc $-c_{ij}$. Max flow ignores them, but [[l14-transportation-assignment-mst|Chapter 14]]'s negative-cycle algorithm uses them.)

> [!example] Claude's example: why backward arcs matter
> Take nodes $s, a, b, t$ with arcs $s \to a$, $s \to b$, $a \to b$, $a \to t$, $b \to t$, all with capacity 1. Suppose your first path is $s \to a \to b \to t$. Now $s \to a$ and $b \to t$ are full, and no forward path is left, although the maximum is 2. The residual network has a backward arc $b \to a$, so $s \to b \to a \to t$ is a path there. Pushing 1 unit along it cancels the flow on $a \to b$, and the result is $s \to a \to t$ plus $s \to b \to t$: a flow of 2.

An **augmenting path** is a path from $s$ to $t$ in the residual network. Ford–Fulkerson:

1. Start with $x_{ij} = 0$ on every arc, or with the flow the question gives you. Build the residual network.
2. Find an augmenting path $P$. If there is none, stop: the flow is maximum.
3. Let $\Delta$ be the smallest residual capacity on $P$.
4. Push $\Delta$ along $P$: add $\Delta$ to $x_{ij}$ for forward arcs, subtract $\Delta$ from the original arc's flow for backward arcs. The flow value grows by $\Delta$.
5. Update the residual network and go back to step 2.

> [!warning] A slip in the pseudo-code
> The course's Ford–Fulkerson pseudo-code sets $\Delta$ to the set $\{u_{ij} - x_{ij} : (i, j) \in P_{st}\}$. It should be the *minimum* of the *residual* capacities on the path, which for a backward arc is $x_{ji} - l_{ji}$, not $u - x$.

### Worked example: the course's max-flow network

Send as much as possible from node 1 to node 5. All lower bounds are 0 and the flow starts at 0.

| Arc | (1, 2) | (1, 3) | (2, 3) | (2, 4) | (3, 4) | (3, 5) | (4, 5) |
|---|---|---|---|---|---|---|---|
| Capacity $u_{ij}$ | 5 | 5 | 1 | 3 | 2 | 3 | 8 |

At the start the residual network is just the network itself. The course runs two iterations and leaves the rest as an exercise; iterations 3 and 4 below are Claude's.

| Iteration | Augmenting path | Residual capacities on it | $\Delta$ | Flow value |
|---|---|---|---|---|
| 1 | $1 \to 2 \to 4 \to 5$ | 5, 3, 8 | 3 | 3 |
| 2 | $1 \to 3 \to 5$ | 5, 3 | 3 | 6 |
| 3 | $1 \to 2 \to 3 \to 4 \to 5$ | 2, 1, 2, 5 | 1 | 7 |
| 4 | $1 \to 3 \to 4 \to 5$ | 2, 1, 4 | 1 | 8 |

Here is the residual network at the start of iteration 3, after 6 units. Solid arcs are forward (room left), dotted arcs are backward (flow you could take back):

```mermaid
flowchart LR
  n1((1)) -->|2| n2((2))
  n1 -->|2| n3((3))
  n2 -->|1| n3
  n3 -->|2| n4((4))
  n4 -->|5| n5((5))
  n2 -.->|3| n1
  n3 -.->|3| n1
  n4 -.->|3| n2
  n5 -.->|3| n3
  n5 -.->|3| n4
```

Arcs (2, 4) and (3, 5) are full, so they have no forward arc. The only way to node 5 is through $4 \to 5$, and the only way into node 4 with room is $3 \to 4$. So iteration 3 takes $1 \to 2 \to 3 \to 4 \to 5$ with $\Delta = \min\{2, 1, 2, 5\} = 1$. After it, $2 \to 3$ is full, and iteration 4 takes $1 \to 3 \to 4 \to 5$ with $\Delta = \min\{2, 1, 4\} = 1$.

Now $3 \to 4$ is full too. Node 1 can still reach nodes 2 and 3, but from there every arc towards 4 or 5 is full, so there is no augmenting path. The maximum flow is 8, with $x_{12} = 4$, $x_{13} = 4$, $x_{23} = 1$, $x_{24} = 3$, $x_{34} = 2$, $x_{35} = 3$, $x_{45} = 5$. Check node 3: in $4 + 1 = 5$, out $2 + 3 = 5$.

**What just happened.** Each iteration found a path with room in the residual network and filled its tightest arc. Different path choices give different intermediate flows but the same maximum. The common slip is forgetting the backward arcs; this example never needed one, but a question that starts from a given flow often does.

> [!question]- Check yourself: what would iteration 1 push if it had picked the path $1 \to 3 \to 4 \to 5$ instead?
> $\Delta = \min\{5, 2, 8\} = 2$, limited by arc (3, 4). The final maximum is still 8, reached by different paths.

**How the MAP asks this:** the MAPs ask only for the result (the maximum flow value, or the minimum cut, next section). The older open questions (2013–2018, 2–4 points) asked for a full Ford–Fulkerson run, sometimes from a given flow, with the residual network drawn.

*Sources: [W910 p42–48]*

## 5. The minimum cut: the bottleneck that proves you're done

How do you know 8 is really the maximum, without trusting that you searched well? You show a bottleneck that no flow can beat.

A **cut** splits the nodes into two groups: $S$, which contains the source, and $T$, which contains the sink. Every unit that goes from $s$ to $t$ must cross from $S$ to $T$ at least once. The **capacity of a cut** is the sum of $u_{ij}$ over the arcs that go from $S$ to $T$. Arcs that go back from $T$ to $S$ don't count. So any flow value is at most the capacity of any cut.

A **minimum cut** is a cut with the smallest capacity. The **max-flow min-cut theorem** says the two meet: the maximum flow value equals the capacity of a minimum cut. Ford–Fulkerson hands you that cut when it stops:

1. In the final residual network, mark every node you can reach from $s$. Those nodes form $S$; the rest form $T$.
2. The cut's arcs are the original arcs from $S$ to $T$. Each is full.
3. The cut's value is the sum of their capacities. It equals the flow value.

### Worked example: the cut in the course's network

In the final residual network of section 4, node 1 reaches node 2 ($x_{12} = 4 < 5$) and node 3 ($x_{13} = 4 < 5$). From node 2, arcs (2, 3) and (2, 4) are full. From node 3, arcs (3, 4) and (3, 5) are full, and the backward arc $3 \to 2$ only leads back into the marked set. So $S = \{1, 2, 3\}$ and $T = \{4, 5\}$.

| Arc from $S$ to $T$ | (2, 4) | (3, 4) | (3, 5) | Total |
|---|---|---|---|---|
| Capacity | 3 | 2 | 3 | 8 |

The cut's capacity is 8, the same as the flow, so the flow is maximum. No other cut is smaller (Claude checked all eight).

> [!tip] Claude's take: the MAP shortcut
> A 30-minute MAP doesn't give you time for a full residual-network run. On a five-node network, do it the other way round. Guess a few cuts around the obvious bottlenecks and take the smallest capacity, which is an upper bound on the flow. Then find a flow with that value by sending flow along two or three paths. If the two numbers match, you're done, and you have both answers the MAP can ask for.

Here's the shortcut on the November 2025 MAP 2 re-do, question 1 (2 points): the maximum flow from 1 to 5 with capacities (1, 2) 8, (1, 3) 14, (3, 2) 4, (2, 4) 6, (3, 4) 2, (3, 5) 10, (4, 5) 10. The options are 22, 20, 16 and 18.

1. Cut $S = \{1\}$: $8 + 14 = 22$. Cut $S = \{1, 2, 3\}$: arcs (2, 4), (3, 4), (3, 5), so $6 + 2 + 10 = 18$. Cut $S = \{1, 2, 3, 4\}$: $10 + 10 = 20$. So the flow is at most 18.
2. Find 18: send 6 along $1 \to 2 \to 4 \to 5$, 2 along $1 \to 3 \to 4 \to 5$ and 10 along $1 \to 3 \to 5$. Arc loads: (1, 2) $6 \le 8$, (1, 3) $12 \le 14$, (4, 5) $8 \le 10$, the rest exactly full.
3. Flow 18 = cut 18, so the answer is 18, option (d), as on the official answer sheet [EXAMS p295].

**What just happened.** A cut gives an upper bound and a flow gives a lower bound. When they're equal, both are optimal. That's the whole theorem, and it's how you check any max-flow answer in seconds.

> [!question]- Check yourself: in the cut $S = \{1, 2\}$ of the re-do network, which arcs count towards the capacity?
> (1, 3) and (2, 4), so $14 + 6 = 20$. Arc (3, 2) goes from $T$ to $S$ and doesn't count.

**How the MAP asks this:** "the value of the minimum cut" or "the value of the maximum flow" (MCQ, 2–2.5 points), or "write the arcs of the minimum cut" (short written answer). The November 2024 re-do and the October 2025 MAP asked for the arcs.

*Sources: [NFEX p3–4], [EXAMS p295–296]*

## Putting it together

The October 2025 MAP 2, question 2 (2 points): find the arcs of the minimum cut from node 1 to node 5, and its value.

```mermaid
flowchart LR
  n1((1)) -->|10| n2((2))
  n1 -->|15| n3((3))
  n3 -->|8| n2
  n2 -->|5| n4((4))
  n3 -->|8| n4
  n3 -->|15| n5((5))
  n4 -->|25| n5
```

Try it on paper first.

> [!success]- Official answer, worked out
>
> *Source: [EXAMS p284]*
>
> **Official answer (handwritten):** minimum cut (1, 3), (2, 4), (3, 2); value 20.
>
> **Ford–Fulkerson (Claude).** Path $1 \to 2 \to 4 \to 5$: $\Delta = \min\{10, 5, 25\} = 5$. Path $1 \to 3 \to 5$: $\Delta = \min\{15, 15\} = 15$. Flow value 20. Now (1, 3) and (2, 4) are full. From node 1 you can reach only node 2 (room $10 - 5 = 5$). From node 2 the only arc out, (2, 4), is full, and there's no backward arc $2 \to 3$ because arc (3, 2) carries nothing. So $S = \{1, 2\}$ and $T = \{3, 4, 5\}$.
>
> **The cut.** Arcs from $S$ to $T$: (1, 3) with 15 and (2, 4) with 5, total 20 = the flow value.
>
> Claude: the official answer also lists (3, 2). That arc crosses the cut from $T$ to $S$, so it adds nothing to the value. The course's typed max-flow answer writes the cut as $C(X, \bar X)$ and adds up only those arcs' capacities [NFEX p4], and by the standard definition $C(X, \bar X)$ holds the arcs from $X$ to $\bar X$. On a MAP, write the forward arcs and the value. If you mention (3, 2), say it crosses backwards and counts 0.

*Sources: [EXAMS p284], [NFEX p4]*

## Key takeaways

- A label $[\text{pred}(i), d(i)]$ stores the best known distance from $s$ and the node before $i$. Read the path backwards along the predecessors.
- Dijkstra (label setting): make the smallest temporary label permanent, scan its arcs, repeat. Only for costs $\ge 0$.
- Bellman–Ford (label correcting): sweep all arcs in a fixed order, pass after pass, until a pass changes nothing. It handles negative arcs and detects negative cycles; Dijkstra does neither.
- "For which $c$ does the path survive?": best route without the arc (a number) against the best route through it (a formula in $c$).
- Residual network: forward arc with $u_{ij} - x_{ij}$, backward arc with $x_{ij} - l_{ij}$. Ford–Fulkerson pushes the smallest residual capacity along an augmenting path until none is left.
- Minimum cut: the nodes reachable from $s$ in the final residual network form $S$. Its capacity counts only arcs from $S$ to $T$, and it equals the maximum flow.
- For MAP MCQs: bound with a cut, match with a flow.

## Words to know

| Term | Meaning |
|---|---|
| label | $[\text{pred}(i), d(i)]$: the predecessor of node $i$ on the best route found so far, and that route's cost |
| temporary label | A label that may still improve |
| permanent label | A final label: $d(i)$ is the true shortest distance |
| label-setting algorithm | Makes one label permanent per iteration (Dijkstra); needs costs $\ge 0$ |
| label-correcting algorithm | Keeps all labels temporary until the end (Bellman–Ford); handles negative arcs |
| negative cycle | A cycle whose arc costs sum to less than 0; shortest paths through it don't exist |
| residual network | For each arc, a forward arc with room $u_{ij} - x_{ij}$ and a backward arc with $x_{ij} - l_{ij}$, zeros left out |
| residual capacity | The capacity of an arc in the residual network |
| augmenting path | A path from $s$ to $t$ in the residual network |
| cut | A split of the nodes into $S$ (with the source) and $T$ (with the sink) |
| capacity of a cut | The sum of $u_{ij}$ over arcs from $S$ to $T$; arcs from $T$ to $S$ don't count |
| minimum cut | A cut with the smallest capacity |
| max-flow min-cut theorem | The maximum flow value equals the capacity of a minimum cut |

## What to skip

- **Tree-based shortest-path algorithms:** named once as the other family, never taught or examined.
- **The primal and dual LP of the shortest-path problem:** the shortest path as an MCNF is in [[l12-network-flows#7. One model, many problems|Chapter 12, section 7]]; its dual (maximise $d_1 - d_5$ with $d_i - d_j \le c_{ij}$) is never asked.
- **The pseudo-code itself:** know the steps, not the notation.
- **Running times:** you know them from TDT4120, and the MAPs don't ask.

## Practice

**Label of node 6 (MAP 2, 2.5 points, seven of the last eight MAP 2s).**

- [[map2-2025-10-20#Q1|October 2025 MAP 2, question 1]]: worked in section 1.
- [[map2-2024-10-22#II.1|October 2024 MAP 2, question II.1]]: same six-node shape with arcs (1, 2) 5, (1, 3) 3, (3, 2) 3, (2, 4) 2, (3, 4) 6, (3, 5) 2, (4, 5) 1, (5, 4) 2, (4, 6) 2, (5, 6) 4. Options $[4, 8]$, $[4, 9]$, $[5, 8]$, $[5, 9]$.

> [!success]- Official answer
>
> *Source: [EXAMS p268]*
>
> **(b) $[4, 9]$, with (d) $[5, 9]$ also marked as correct.** Node 3 gets 3, nodes 2 and 5 get 5 (2 directly, 5 via 3). Node 4 gets $\min(5 + 2, 3 + 6, 5 + 2) = 7$, and node 6 gets $\min(7 + 2, 5 + 4) = 9$: a tie between predecessors 4 and 5 (Claude).

- [[map2-redo-2024-11-06#II.1|November 2024 MAP 2 re-do, question II.1]]: the same network with the two arcs between 4 and 5 swapped, (4, 5) cost 2 and (5, 4) cost 1. Answer (a) $[4, 8]$: node 4 now gets $5 + 1 = 6$ from node 5, and node 6 gets $6 + 2 = 8$ [EXAMS p274].
- [[map2-2023-10-25#I.1|October 2023 MAP 2]] (I.1, answer (b) $[5, 12]$) and [[map2-redo-2023-11-06#I.1|November 2023 re-do]] (I.1, answer (d) $[5, 9]$), worked on their pages, and the two 2022 MAP 2s ([[map2-2022-10-31#II.1|October]] and [[map2-redo-2022-11-14#II.1|November re-do]], II.1) [EXAMS p218–223, p230–235, p247, p252].
- Statements: [[final-2022-02-23#III.3|February 2022 exam, question III.3]]. Of four claims about Dijkstra, only "it uses temporary and permanent labels" is true; it doesn't solve min-cost flow, assignment or max flow [EXAMS p208]. Bellman–Ford statements: [[final-2021-11-25#III.1|November 2021 III.1]].

**Bellman–Ford and Dijkstra by hand (older open questions, 3.5–4 points).**

- January 2020 re-do, question 2.2: worked in section 2.
- A 4-point Dijkstra question solved in the network-flow exercise set: arcs (1, 2) 4, (1, 3) 16, (2, 3) 2, (2, 4) 10, (2, 6) 11, (3, 4) 14, (4, 5) 4, (5, 3) 2, (4, 6) 20, (5, 6) 4. Official labels: 2 $[1, 4]$, 3 $[2, 6]$, 4 $[2, 14]$, 5 $[4, 18]$, 6 $[2, 15]$ [NFEX p1]. The next page solves a Bellman–Ford run with the same arc-order table [NFEX p2].
- January 2018 re-do, question 2.2 (Bellman–Ford) [EXAMS p156–162].
- Negative cycles: [[map2-2024-10-22#II.4|October 2024 MAP 2, II.4]], in section 2.

**Sensitivity.** [[map2-redo-2025-11-05#Q2|November 2025 MAP 2 re-do, question 2]]: worked in section 3.

**Maximum flow and minimum cut.**

- [[map2-2025-10-20#Q2|October 2025 MAP 2, question 2]]: [[l13-shortest-paths-and-max-flow#Putting it together]]. [[map2-redo-2025-11-05#Q1|November 2025 re-do, question 1]]: section 5.
- [[map2-redo-2024-11-06#II.3|November 2024 MAP 2 re-do, question II.3]] (2.5 points): write all the arcs of the minimum cut from 1 to 6, with capacities (1, 2) 3, (1, 3) 4, (3, 2) 1, (2, 4) 1, (3, 4) 1, (3, 5) 2, (4, 5) 3, (4, 6) 5, (5, 6) 4.

> [!success]- Official answer
>
> *Source: [EXAMS p275]*
>
> **Answer: (2, 4), (3, 4), (3, 5)** (handwritten). That's $S = \{1, 2, 3\}$, capacity $1 + 1 + 2 = 4$. A flow of 4: 1 along $1 \to 2 \to 4 \to 6$, 1 along $1 \to 3 \to 4 \to 6$, 2 along $1 \to 3 \to 5 \to 6$ (Claude).

- [[map2-2023-10-25#I.3|October 2023 MAP 2, I.3]] (worked on its page), and [[map2-redo-2022-11-14#II.2|November 2022 re-do, II.2]]: value of the minimum cut, both answer (a) 4 [EXAMS p230–235, p246–250].
- Statements: [[final-2022-02-23#III.1|February 2022 exam, III.1]]: the maximum flow equals the capacity of the *minimum* cut (not "maximum cut", not "minimum flow") [EXAMS p207].
- January 2013 final, B2.1 (2 points), solved in the exercise set: Ford–Fulkerson from a given flow on a seven-node network. One augmenting path $1 \to 2 \to 5 \to 7$ with $\Delta = 4$ takes the flow to 15, and the cut (2, 5), (4, 5), (6, 5), (6, 7) has capacity $4 + 4 + 1 + 6 = 15$ [NFEX p3–4].
- Older open Ford–Fulkerson questions: December 2013 partial 2.2, January 2017 re-do 2.1, January 2018 re-do 2.1 [EXAMS p40–46, p128–132, p156–162].

**Exercise sheet (no official solutions).** Exercise 7: three shortest-path instances, plus "is arc (5, 3) needed, and what if its cost were $-7$?". Exercise 8: two max-flow instances with their minimum cuts. Exercise 9: Ford–Fulkerson from a given starting flow [EXR p4–6].

## Slide map

| Section | Slides and notes (PDF pages) |
|---|---|
| 1. Dijkstra | W910 p36, p39–40 · NFEX p1 |
| 2. Bellman–Ford | W910 p36, p41 · NFEX p2 |
| 3. Will the shortest path survive a change? | (exam only: EXAMS p296) |
| 4. Residual network and Ford–Fulkerson | W910 p42–48 |
| 5. The minimum cut | NFEX p3–4 (not in the slides) |
| Putting it together | EXAMS p284 |
| Skipped (see What to skip) | W910 p35–38 (introduction, tree-based algorithms, shortest-path LP and dual) |
