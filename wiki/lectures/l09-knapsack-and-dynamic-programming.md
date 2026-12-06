---
title: "Chapter 9 · The knapsack problem by enumeration and dynamic programming"
type: lecture
chapter: 9
sources: [W56, LS, EXR, EXAMS, W1112]
map: 1
tier: must
hours: 2.5
topics: []
tags: [lecture, integer-programming, dynamic-programming]
updated: 2026-12-05
---

> [!abstract] In this chapter
> Two exact ways to solve a small knapsack by hand: list every choice in a tree, or turn the problem into a longest path through a layered network and solve it by dynamic programming. Every MAP 1 since 2022 has one question on that network, worth 2–2.5 points. A short preview of the greedy heuristic closes the chapter. MAP 1. Time: about 2.5 hours.

## Before you start

- **The knapsack model.** [[l07-building-milp-models#3. Knapsacks: items, capacities and copies|Chapter 7, section 3]] writes it as a binary program. This chapter solves it, so the model isn't repeated here.
- **Shortest paths in an acyclic graph (TDT4120).** You go through the nodes in topological order and keep, for each node, its best distance so far and its predecessor. Section 3 does exactly this, with "longest" in place of "shortest".

## What you'll be able to do

- Draw the enumeration tree of a small knapsack, prune it by feasibility and pick the best leaf.
- Build the course's dynamic programming network for a knapsack: one layer per item, one state per amount of capacity used.
- Compute the [predecessor, value] label of any state, as the MAP asks.
- Trace the optimal path back from $t$, and turn any path into a choice of items.
- Run the greedy heuristic and its improved version, and explain why neither is guaranteed to find the optimum.

## 1. Listing every choice: the enumeration tree

You have a bag that holds 5 units of weight and four items to choose from. This is the knapsack problem of Chapter 7: choose the items with the largest total value whose total weight fits. Here is the example this chapter runs on:

| Item $j$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Value $v_j$ | 4 | 1 | 5 | 6 |
| Weight $w_j$ | 3 | 2 | 1 | 4 |

With $x_j = 1$ if item $j$ goes in the bag and $x_j = 0$ if it stays out, the model is

$$
\max\ 4x_1 + x_2 + 5x_3 + 6x_4 \quad \text{subject to} \quad 3x_1 + 2x_2 + x_3 + 4x_4 \le 5, \qquad x_j \in \{0, 1\}.
$$

Each item is in or out, so there are only $2^4 = 16$ possible choices. A problem this small can be solved by listing all of them. The only question is how to list them without missing any.

### Decide one item at a time

Picture the choices as a tree. At the top, nothing is decided. Item 1 splits it into two branches: left for "out" ($x_1 = 0$), right for "in" ($x_1 = 1$). Each of those splits again on item 2, and so on. After four levels you have 16 leaves, and the path down to each leaf spells out one complete choice. For example, 0011 means items 3 and 4 in, items 1 and 2 out.

This is the **enumeration tree**, also called a binary decision tree. To solve the problem with it, compute the weight and value of every leaf, throw away the leaves that weigh more than 5, and keep the most valuable of the rest.

### Pruning: stop as soon as the bag overflows

You don't have to go all the way down every branch. Weights only add up as you go down, so once a partial choice weighs more than 5, every leaf below it is infeasible too. You can cut the branch right there. This is **pruning by feasibility**.

For example, taking items 1, 2 and 3 already weighs $3 + 2 + 1 = 6 > 5$. Nothing you decide about item 4 can fix that. So the node 111 is cut, and the two leaves under it, 1110 and 1111, are never written down.

![[l09-enumeration-tree.svg]]
*The enumeration tree of the example. Each circle shows the weight used so far; left branches leave the item out, right branches put it in. Red crosses mark pruned nodes, with the weight that broke the capacity below them, and the faded branches are never drawn. Each leaf shows the choice, its weight w and its value v; the best leaf, 0011, is dark green. Redrawn from the Weeks 5–6 slides.*

### Worked example: the nine feasible choices

Pruning keeps 9 of the 16 leaves. Here they are with their weights and values:

| Choice $x_1 x_2 x_3 x_4$ | Items in | Weight | Value |
|---|---|---|---|
| 0000 | none | 0 | 0 |
| 0001 | 4 | 4 | 6 |
| 0010 | 3 | 1 | 5 |
| 0011 | 3, 4 | 5 | **11** |
| 0100 | 2 | 2 | 1 |
| 0110 | 2, 3 | 3 | 6 |
| 1000 | 1 | 3 | 4 |
| 1010 | 1, 3 | 4 | 9 |
| 1100 | 1, 2 | 5 | 5 |

The best is 0011: take items 3 and 4, for a value of 11, using all 5 units. The full tree has $1 + 2 + 4 + 8 + 16 = 31$ nodes, and the pruned tree keeps 23 of them.

**What just happened.** You listed every choice by deciding one item per level, and cut each branch the moment it overflowed. The catch is size: the tree doubles with every item. With 30 items it would have $2^{30}$ leaves, over a billion (Claude). Pruning helps, but it can't stop the doubling. Section 2 can.

> [!question]- Check yourself: is the node 0101 (items 2 and 4) kept or pruned, and at which level?
> It weighs $2 + 4 = 6 > 5$, so it's pruned. Up to item 3, the partial choice 010 weighs only 2, so the cut happens at the last level, when item 4 is added.

**How the MAP asks this:** the MAPs don't ask for this tree. The idea comes back in [[l10-branch-and-bound|Chapter 10]], though: branch-and-bound grows the same kind of tree and prunes it with more rules than feasibility.

*Sources: [W56 p19–22]*

## 2. Dynamic programming: merge choices that look the same

Look at two branches of the tree once items 1–3 are decided: 100 (item 1 only) and 011 (items 2 and 3). Both have used 3 units of capacity, and both still have item 4 to decide. So they face exactly the same future: whatever you can add to one, you can add to the other, with the same result. The one with more value now, 011 with $1 + 5 = 6$ against 4, is at least as good however you finish. You can forget 100 for good.

That's the idea of **dynamic programming**: solve the problem one step at a time, and after each step keep only the best way to reach each situation. You know the technique from TDT4120. The course draws it for the knapsack as a network, and the MAPs always use that picture.

### The layered network

- A start node $s$: nothing decided, nothing used.
- One **layer** per item; it's the course's name for a step (a stage) of the dynamic program. Layer $j$ holds the situations after items $1, \dots, j$ have been decided.
- In layer $j$, a **state** $j^k$ is the situation "items 1 to $j$ decided, $k$ units of capacity used". The superscript is a name, not a power: $3^1$ reads "after item 3, 1 unit used".
- Two arcs leave each state $(j-1)^k$. A horizontal arc to $j^k$ with value 0 stands for skipping item $j$. A diagonal arc to $j^{k + w_j}$ with value $v_j$ stands for taking item $j$; it exists only if $k + w_j \le C$, the capacity.
- From every state in the last layer, an arc with value 0 leads to an end node $t$.

Only states that some choice actually reaches are drawn. No combination of items 1 and 2 weighs exactly 1, for example, so layer 2 has no state $2^1$.

![[l09-dp-network.svg]]
*The layered network of the example. Each column is a layer and each row is the capacity used so far. So a horizontal arc skips an item, and a diagonal arc takes it, dropping by the item's weight. Blue numbers are the values of taken items. Redrawn from the Weeks 5–6 slides.*

Now follow any path from $s$ to $t$. At each layer it either skips or takes the item, and it never goes past the capacity, so it is exactly one feasible choice of items. Its length, the sum of its arc values, is that choice's total value. Every feasible choice gives a path too. So the best knapsack is the **longest path** from $s$ to $t$.

### Worked example: building the layers

Start from $s$ with 0 used. Every state sends a skip arc straight on and, if the item fits, a take arc down by the item's weight:

| Layer (item, weight) | States it starts from | Skip arcs land on | Take arcs land on |
|---|---|---|---|
| 1 (item 1, $w = 3$) | $s$ | $1^0$ | $1^3$ |
| 2 (item 2, $w = 2$) | $1^0$, $1^3$ | $2^0$, $2^3$ | $2^2$, $2^5$ |
| 3 (item 3, $w = 1$) | $2^0$, $2^2$, $2^3$, $2^5$ | $3^0$, $3^2$, $3^3$, $3^5$ | $3^1$, $3^3$, $3^4$; none from $2^5$ ($5 + 1 > 5$) |
| 4 (item 4, $w = 4$) | $3^0$ to $3^5$ | $4^0$ to $4^5$, one each | $4^4$ from $3^0$, $4^5$ from $3^1$; none from the others |

Notice $3^3$: two arcs land on it, a take arc from $2^2$ and a skip arc from $2^3$. Those are exactly the branches 011 and 100 from the start of this section, now meeting in one node. The same happens at $4^4$ and $4^5$. Every such meeting is a place where the tree keeps two branches and the network keeps one node.

So the network has 18 states plus $s$ and $t$, against 31 nodes in the full tree. The gap grows fast. With whole-number weights, a layer never holds more than $C + 1$ states (capacity used from 0 to $C$). So the network grows like $n(C + 1)$ for $n$ items, while the tree grows like $2^n$ (Claude).

**What just happened.** A state remembers only what matters for the future: which items are still to decide (its layer) and how much room is left (its superscript). Two choices with the same state have the same future, so the network merges them. The most common slip is reading the superscript as the room *left*; it's the capacity *used*.

> [!question]- Check yourself: if the capacity were 4 instead of 5, which states would layer 2 have?
> From $s$, layer 1 has $1^0$ and $1^3$. From $1^0$, skipping item 2 gives $2^0$ and taking it gives $2^2$. From $1^3$, skipping gives $2^3$, but taking would need $3 + 2 = 5 > 4$ units. So layer 2 is $2^0$, $2^2$ and $2^3$.

**How the MAP asks this:** the MAP always draws the network for you, in this layout: $s$, one layer per item with superscripts for the capacity used, then $t$. It calls the figure a "dynamic programming tree" [EXAMS p291]. You only need to read it.

*Sources: [W56 p23–24]*

## 3. Labels: the longest path, one layer at a time

How do you find the longest path without listing every path? Exactly as for shortest paths in an acyclic graph in TDT4120. Go through the nodes from left to right and give each one a **label** [predecessor, value]. The value is the largest total of any path from $s$ to that node, and the predecessor is the node that best path arrives from. It's TDT4120's pair of predecessor and distance, with max in place of min.

### The method

1. Give $s$ the label $[-, 0]$.
2. Go layer by layer. For each state, look at the arcs that enter it (never more than two). For each arc, add its value to the value in the label of the node it comes from.
3. The largest sum becomes the state's value, and the node that arc comes from becomes its predecessor.
4. Give $t$ the largest value in the last layer. That value is the optimal value of the knapsack.
5. Follow the predecessors from $t$ back to $s$. Wherever the superscript grows, that layer's item was taken.

In symbols, write $V(j^k)$ for the value in the label of state $j^k$. Then

$$
V(j^k) = \max\bigl\{\, V\bigl((j-1)^k\bigr),\ \ V\bigl((j-1)^{k - w_j}\bigr) + v_j \,\bigr\},
$$

where the second option counts only if the state $(j-1)^{k - w_j}$ exists. In words: to reach state $j^k$ in the best way, you either reach $(j-1)^k$ in the best way and skip item $j$, or reach $(j-1)^{k - w_j}$ in the best way and take item $j$. Whichever ends higher wins.

### Worked example: every label of the example

Where two arcs enter a state, both candidates are shown and the winner is in bold:

| State | Arcs in: label value + arc value | Label |
|---|---|---|
| $1^0$ | from $s$: 0 + 0 = 0 | $[s, 0]$ |
| $1^3$ | from $s$: 0 + 4 = 4 | $[s, 4]$ |
| $2^0$ | from $1^0$: 0 + 0 = 0 | $[1^0, 0]$ |
| $2^2$ | from $1^0$: 0 + 1 = 1 | $[1^0, 1]$ |
| $2^3$ | from $1^3$: 4 + 0 = 4 | $[1^3, 4]$ |
| $2^5$ | from $1^3$: 4 + 1 = 5 | $[1^3, 5]$ |
| $3^0$ | from $2^0$: 0 + 0 = 0 | $[2^0, 0]$ |
| $3^1$ | from $2^0$: 0 + 5 = 5 | $[2^0, 5]$ |
| $3^2$ | from $2^2$: 1 + 0 = 1 | $[2^2, 1]$ |
| $3^3$ | from $2^3$: 4 + 0 = 4, or from $2^2$: 1 + 5 = **6** | $[2^2, 6]$ |
| $3^4$ | from $2^3$: 4 + 5 = 9 | $[2^3, 9]$ |
| $3^5$ | from $2^5$: 5 + 0 = 5 | $[2^5, 5]$ |
| $4^0$ | from $3^0$: 0 + 0 = 0 | $[3^0, 0]$ |
| $4^1$ | from $3^1$: 5 + 0 = 5 | $[3^1, 5]$ |
| $4^2$ | from $3^2$: 1 + 0 = 1 | $[3^2, 1]$ |
| $4^3$ | from $3^3$: 6 + 0 = 6 | $[3^3, 6]$ |
| $4^4$ | from $3^4$: 9 + 0 = **9**, or from $3^0$: 0 + 6 = 6 | $[3^4, 9]$ |
| $4^5$ | from $3^5$: 5 + 0 = 5, or from $3^1$: 5 + 6 = **11** | $[3^1, 11]$ |
| $t$ | the largest of 0, 5, 1, 6, 9, 11 | $[4^5, 11]$ |

Now trace back from $t$: $t \leftarrow 4^5 \leftarrow 3^1 \leftarrow 2^0 \leftarrow 1^0 \leftarrow s$. Read forwards, the superscripts are 0, 0, 0, 1, 5. They don't change at items 1 and 2, so those are skipped. They grow by 1 at item 3 and by 4 at item 4, so those are taken. The solution is $x = (0, 0, 1, 1)$ with value 11: the same answer the tree gave in section 1.

![[l09-dp-labels.svg]]
*The same network with every label in red and the longest path in green. Redrawn from the Weeks 5–6 slides.*

When a state has two candidates, write both next to it and cross out the smaller one. It costs a second and makes a slip easy to spot later; the course's own worked network does the same at $4^4$.

**What just happened.** Each state was settled once, from at most two candidates, so the work grows with the number of states rather than the number of choices. The value answers "how good can I be here?", and the predecessor answers "how did I get here?", which is what lets you rebuild the solution at the end. Two common slips: the first entry of a label is a node, such as $3^1$, not a number; and a state's value counts only the items before it.

> [!question]- Check yourself: if item 4 were worth 3 instead of 6, what would the labels of $4^4$, $4^5$ and $t$ be, and what's the new optimum?
> Only the last layer changes. At $4^4$, skipping from $3^4$ gives 9 and taking from $3^0$ gives $0 + 3 = 3$, so $[3^4, 9]$. At $4^5$, skipping from $3^5$ gives 5 and taking from $3^1$ gives $5 + 3 = 8$, so $[3^1, 8]$. The best in the last layer is now 9, so $t$ gets $[4^4, 9]$. Tracing back, $t \leftarrow 4^4 \leftarrow 3^4 \leftarrow 2^3 \leftarrow 1^3 \leftarrow s$: take items 1 and 3, weight 4, value 9.

**How the MAP asks this:** four MAP 1s asked for one label, such as "what is the label of state $4^4$?", with four [predecessor, value] options [EXAMS p215, p227, p239, p244]. All four are in [[l09-knapsack-and-dynamic-programming#Practice]].

*Sources: [W56 p23–24]*

## 4. The MAP question, worked: which path is optimal?

Since 2024 the MAP has asked instead which of four paths is optimal. Here is the November 2025 MAP 1 re-do, question 5 (2 points).

> [!question] November 2025 MAP 1 re-do, question 5
> A knapsack with capacity 6 has five items, with values 10, 3, 7, 6, 5 and weights 3, 3, 2, 2, 1. The paper draws the dynamic programming network and asks which path is the optimal solution:
>
> - (a) $s \to 1^0 \to 2^3 \to 3^5 \to 4^5 \to 5^6 \to t$
> - (b) $s \to 1^0 \to 2^3 \to 3^5 \to 4^5 \to 5^5 \to t$
> - (c) $s \to 1^3 \to 2^3 \to 3^5 \to 4^5 \to 5^6 \to t$
> - (d) $s \to 1^3 \to 2^6 \to 3^6 \to 4^6 \to 5^6 \to t$

### Way 1: label the whole network

Labelling layer by layer as in section 3 gives these labels. Where two arcs compete, the losing candidate is in brackets.

| Layer (item: value, weight) | Labels |
|---|---|
| 1 (item 1: 10, 3) | $1^0\ [s, 0]$; $1^3\ [s, 10]$ |
| 2 (item 2: 3, 3) | $2^0\ [1^0, 0]$; $2^3\ [1^3, 10]$ (loses: $1^0$, 0 + 3); $2^6\ [1^3, 13]$ |
| 3 (item 3: 7, 2) | $3^0\ [2^0, 0]$; $3^2\ [2^0, 7]$; $3^3\ [2^3, 10]$; $3^5\ [2^3, 17]$; $3^6\ [2^6, 13]$ |
| 4 (item 4: 6, 2) | $4^0\ [3^0, 0]$; $4^2\ [3^2, 7]$ (loses: $3^0$, 0 + 6); $4^3\ [3^3, 10]$; $4^4\ [3^2, 13]$; $4^5\ [3^5, 17]$ (loses: $3^3$, 10 + 6); $4^6\ [3^6, 13]$ |
| 5 (item 5: 5, 1) | $5^0\ [4^0, 0]$; $5^1\ [4^0, 5]$; $5^2\ [4^2, 7]$; $5^3\ [4^2, 12]$ (loses: $4^3$, 10); $5^4\ [4^3, 15]$ (loses: $4^4$, 13); $5^5\ [4^4, 18]$ (loses: $4^5$, 17); $5^6\ [4^5, 22]$ (loses: $4^6$, 13) |
| $t$ | $[5^6, 22]$ |

Trace back: $t \leftarrow 5^6 \leftarrow 4^5 \leftarrow 3^5 \leftarrow 2^3 \leftarrow 1^3 \leftarrow s$. That's option (c). The superscripts 0, 3, 3, 5, 5, 6 grow at items 1, 3 and 5, so you take those three: weight $3 + 2 + 1 = 6$, value $10 + 7 + 5 = 22$. The official answer is C [EXAMS p289].

![[l09-map-2025-redo.svg]]
*The re-do's network with every label added and the optimal path, option (c), in green. The paper prints the network without labels.*

### Way 2: decode the four options

Labelling 23 states takes a while in a 30-minute paper, and this question type has a faster route. Each option is a path, so it's a choice of items: an item is taken exactly where the superscript jumps. Decode each option, check that it fits, and add up its value:

| Option | Superscripts | Items taken | Weight | Value |
|---|---|---|---|---|
| (a) | 0, 0, 3, 5, 5, 6 | 2, 3, 5 | 6 | 3 + 7 + 5 = 15 |
| (b) | 0, 0, 3, 5, 5, 5 | 2, 3 | 5 | 3 + 7 = 10 |
| (c) | 0, 3, 3, 5, 5, 6 | 1, 3, 5 | 6 | 10 + 7 + 5 = 22 |
| (d) | 0, 3, 6, 6, 6, 6 | 1, 2 | 6 | 10 + 3 = 13 |

Option (c) has the largest value. Way 1 confirms that 22 is the best of all choices, not just of these four.

> [!tip] Claude's take: work smart under time pressure
> For "which path is optimal?", decode the four options first; it takes a minute. That relies on one option being right, which the question promises. For "what is the label of state X?", you need labels, but only for the states that lead into X. Start at X, note the (at most two) states its arcs come from, then theirs, and compute just those, left to right.

**What just happened.** A path in the network is a choice of items, so a path question is a knapsack question in disguise. Labels find the best path among all of them; decoding compares a handful of candidates.

> [!question]- Check yourself: the October 2025 MAP 1, question 5, has the same weights, capacity and four options, but values 7, 6, 5, 4, 3. Which path is optimal?
> Decode as above. (a) takes items 2, 3, 5 for $6 + 5 + 3 = 14$; (b) takes items 2, 3 for 11; (c) takes items 1, 3, 5 for $7 + 5 + 3 = 15$; (d) takes items 1, 2 for 13. So (c), with value 15, and the official answer is C. *Claude's check:* labelling the whole network gives $t$ the label $[5^6, 15]$, so 15 is the true optimum.
>
> *Source: [EXAMS p277, p279]*

**How the MAP asks this:** four MAP 1s asked "which path is optimal?" [EXAMS p259, p264, p279, p291]. The two from 2024 are in [[l09-knapsack-and-dynamic-programming#Practice]].

*Sources: [EXAMS p289, p291–292]*

## 5. A preview: the greedy heuristic

Enumeration and dynamic programming are exact: they always find the optimum. Sometimes you'd rather have a good answer fast. A method that quickly builds a good feasible solution, with no guarantee that it's the best, is a **heuristic**.

The natural heuristic for a knapsack ranks the items by value per unit of weight, $v_j / w_j$, which is the **value-to-weight ratio**. An item with a high ratio gives a lot of value for the room it takes. The **greedy heuristic** then works in three steps:

1. Sort the items from the highest ratio to the lowest.
2. Put them in the bag in that order, as long as they fit.
3. Stop at the first item that doesn't fit.

The **improved greedy heuristic** changes step 3: it skips an item that doesn't fit and keeps going down the list. It's slower, but it can only end with more in the bag, never less (Claude). Both are constructive heuristics: they build a solution from scratch, one item at a time.

### Worked example: exercise 1(a)

Take the first instance of exercise 1 on the exercise sheet; the course's local-search notes use it too:

| Item | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Value | 8 | 10 | 2 | 5 | 7 |
| Weight | 2 | 4 | 1 | 3 | 5 |
| Ratio | 4 | 2.5 | 2 | 1.67 | 1.4 |

The capacity is 5, and the items are already sorted by ratio.

- **Greedy.** Item 1 fits (2 used). Item 2 would need $2 + 4 = 6 > 5$, so stop. Solution $(1, 0, 0, 0, 0)$, value 8.
- **Improved greedy.** Skip item 2 and go on. Item 3 fits (3 used). Item 4 would need $3 + 3 = 6$ and item 5 would need $3 + 5 = 8$, so both are skipped. Solution $(1, 0, 1, 0, 0)$, value 10.

Neither is optimal. The best choice is items 1 and 4, which fill the bag exactly ($2 + 3 = 5$) for a value of 13; [[l09-knapsack-and-dynamic-programming#Putting it together]] finds it by dynamic programming. The improved version took item 3 because it fit, and that one unit is exactly what later blocks item 4.

**What just happened.** Greedy is fast and often decent, but it never undoes an early choice, so it can miss the optimum. That's the difference between a heuristic and the exact methods of sections 1–3.

> [!question]- Check yourself: run the greedy heuristic on the example of sections 1–3 (values 4, 1, 5, 6; weights 3, 2, 1, 4; capacity 5). Is it optimal there?
> The ratios are $4/3 \approx 1.33$, $1/2 = 0.5$, $5/1 = 5$ and $6/4 = 1.5$, so the order is items 3, 4, 1, 2. Item 3 fits (1 used), item 4 fits (5 used), and item 1 doesn't ($5 + 3 = 8 > 5$), so stop. The result is items 3 and 4 with value 11, which is the optimum here. Greedy *can* be optimal; it just isn't guaranteed.

**How the MAP asks this:** not in MAP 1. MAP 2's heuristics group asks about constructive heuristics and knapsack neighbourhoods, for example the November 2025 re-do's question 8 [EXAMS p299]. [[l16-heuristics-and-metaheuristics|Chapter 16]] covers heuristics in full, and [[l10-branch-and-bound|Chapter 10]] reuses the ratio ordering for a different purpose.

*Sources: [LS p4–5, p7–8], [EXR p2]*

## Putting it together

Exercise 1(a) once more, now solved exactly: maximise $8x_1 + 10x_2 + 2x_3 + 5x_4 + 7x_5$ subject to $2x_1 + 4x_2 + x_3 + 3x_4 + 5x_5 \le 5$, $x_j \in \{0, 1\}$. Build the layers, label every state, trace back, and compare the result with the greedy answers of section 5. Try it on paper before opening the solution.

> [!note]- Claude-written solution (verified 2026-12-05 by script: dynamic programming and all 32 choices)
> Where two arcs compete, the losing candidate is in brackets.
>
> | Layer (item: value, weight) | Labels |
> |---|---|
> | 1 (item 1: 8, 2) | $1^0\ [s, 0]$; $1^2\ [s, 8]$ |
> | 2 (item 2: 10, 4) | $2^0\ [1^0, 0]$; $2^2\ [1^2, 8]$; $2^4\ [1^0, 10]$ |
> | 3 (item 3: 2, 1) | $3^0\ [2^0, 0]$; $3^1\ [2^0, 2]$; $3^2\ [2^2, 8]$; $3^3\ [2^2, 10]$; $3^4\ [2^4, 10]$; $3^5\ [2^4, 12]$ |
> | 4 (item 4: 5, 3) | $4^0\ [3^0, 0]$; $4^1\ [3^1, 2]$; $4^2\ [3^2, 8]$; $4^3\ [3^3, 10]$ (loses: $3^0$, 0 + 5); $4^4\ [3^4, 10]$ (loses: $3^1$, 2 + 5); $4^5\ [3^2, 13]$ (loses: $3^5$, 12) |
> | 5 (item 5: 7, 5) | $5^0\ [4^0, 0]$; $5^1\ [4^1, 2]$; $5^2\ [4^2, 8]$; $5^3\ [4^3, 10]$; $5^4\ [4^4, 10]$; $5^5\ [4^5, 13]$ (loses: $4^0$, 0 + 7) |
> | $t$ | $[5^5, 13]$ |
>
> Layer 2 has no take arc from $1^2$, because $2 + 4 = 6 > 5$. In layer 5, item 5 (weight 5) fits only on top of $4^0$.
>
> Trace back: $t \leftarrow 5^5 \leftarrow 4^5 \leftarrow 3^2 \leftarrow 2^2 \leftarrow 1^2 \leftarrow s$. The superscripts 0, 2, 2, 2, 5, 5 grow at items 1 and 4. So $x = (1, 0, 0, 1, 0)$, weight 5, value 13, against 8 for greedy and 10 for improved greedy.
>
> The October 2022 MAP 1 used the first four items of this instance and asked for the label of $4^3$. You've just computed it: $[3^3, 10]$, which is the official answer (d) [EXAMS p215].

*Sources: [EXR p2], [LS p8]*

## Key takeaways

- A knapsack with $n$ items has $2^n$ choices. The enumeration tree lists them, one level per item; pruning by feasibility cuts a branch as soon as its weight passes the capacity.
- Dynamic programming merges choices that reach the same state (same items decided, same capacity used). Their futures are identical, so only the more valuable one matters.
- The course's network: $s$, one layer per item, states $j^k$ with $k$ the capacity used, a skip arc (value 0) and a take arc (value $v_j$, down by $w_j$) out of each state, and arcs of value 0 into $t$. Every $s$–$t$ path is a feasible choice, and the best knapsack is the longest path.
- Labels [predecessor, value] go left to right: a state's value is the best of (tail's value + arc value) over its one or two incoming arcs. $t$'s value is the optimum, and the predecessors lead back to the solution.
- Item $j$ is in a path's choice exactly when the superscript jumps at layer $j$. For "which path is optimal?", decoding the four options is the quick route.
- Greedy (best value-to-weight ratio first) is fast but not guaranteed to be optimal; the improved version keeps going after an item that doesn't fit.

## Words to know

| Term | Meaning |
|---|---|
| enumeration tree | A binary tree that lists every choice of items, one level per item (also called a binary decision tree) |
| pruning by feasibility | Cutting a branch as soon as its partial choice breaks a constraint, since everything below it is infeasible too |
| dynamic programming | Solving a problem one step at a time, keeping only the best way to reach each state |
| layer | One step (stage) of the dynamic program; in the knapsack, one item |
| state | A node $j^k$ of the network: items 1 to $j$ decided, $k$ units of capacity used |
| longest path | The $s$–$t$ path with the largest total arc value; in this network, the best knapsack |
| label | [predecessor, value] at a node: the best total of a path from $s$ to the node, and the node that path arrives from |
| heuristic | A method that quickly builds a good feasible solution, with no guarantee that it's optimal |
| value-to-weight ratio | $v_j / w_j$: an item's value per unit of weight |
| greedy heuristic | Add items in decreasing ratio order while they fit, and stop at the first one that doesn't |
| improved greedy heuristic | The same, but skip an item that doesn't fit and keep going down the list |

## What to skip

- **The first part of the Weeks 5–6 deck (W56 p1–18):** the catalogue of combinatorial models, which [[l07-building-milp-models|Chapter 7]] covers. Nothing there is about solving.
- **The rest of the local-search notes (LS p9 onwards):** the nearest-neighbour tour, improvement heuristics and local search belong to [[l16-heuristics-and-metaheuristics|Chapter 16]].
- **The bibliography (W56 p25–26).**

## Practice

- **Warm-up:** the check questions in sections 1–5.
- **Exercise sheet, exercise 1.** Part (a) is solved in [[l09-knapsack-and-dynamic-programming#Putting it together]]; parts (b) and (c) are below. Exercise 2 solves the same three instances by branch-and-bound, in [[l10-branch-and-bound|Chapter 10]].

> [!question] Exercise 1(b) and 1(c)
> (b) Maximise $17x_1 + 10x_2 + 25x_3 + 17x_4$ subject to $5x_1 + 3x_2 + 8x_3 + 7x_4 \le 12$, $x_j \in \{0, 1\}$.
>
> (c) Maximise $7x_1 + 5.5x_2 + 3.5x_3 + 5.5x_4$ subject to $4.5x_1 + 3x_2 + 2x_3 + 3x_4 \le 7$, $x_j \in \{0, 1\}$.

> [!note]- Claude-written solutions (verified 2026-12-05 by script: dynamic programming and all 16 choices)
> **Part (b).** Losing candidates in brackets.
>
> | Layer | Labels |
> |---|---|
> | 1 (item 1: 17, 5) | $1^0\ [s, 0]$; $1^5\ [s, 17]$ |
> | 2 (item 2: 10, 3) | $2^0\ [1^0, 0]$; $2^3\ [1^0, 10]$; $2^5\ [1^5, 17]$; $2^8\ [1^5, 27]$ |
> | 3 (item 3: 25, 8) | $3^0\ [2^0, 0]$; $3^3\ [2^3, 10]$; $3^5\ [2^5, 17]$; $3^8\ [2^8, 27]$ (loses: $2^0$, 0 + 25); $3^{11}\ [2^3, 35]$ |
> | 4 (item 4: 17, 7) | $4^0\ [3^0, 0]$; $4^3\ [3^3, 10]$; $4^5\ [3^5, 17]$; $4^7\ [3^0, 17]$; $4^8\ [3^8, 27]$; $4^{10}\ [3^3, 27]$; $4^{11}\ [3^{11}, 35]$; $4^{12}\ [3^5, 34]$ |
> | $t$ | $[4^{11}, 35]$ |
>
> Trace back: $t \leftarrow 4^{11} \leftarrow 3^{11} \leftarrow 2^3 \leftarrow 1^0 \leftarrow s$, so take items 2 and 3: $x = (0, 1, 1, 0)$, weight 11, value 35. Greedy (ratios 3.4, 3.33, 3.13, 2.43) takes items 1 and 2 and stops at item 3, for 27; the improved version can't add item 4 either, so it also ends at 27.
>
> **Part (c).** The weights aren't whole numbers, which changes nothing: the states are simply the capacities that can be reached.
>
> | Layer | Labels |
> |---|---|
> | 1 (item 1: 7, 4.5) | $1^0\ [s, 0]$; $1^{4.5}\ [s, 7]$ |
> | 2 (item 2: 5.5, 3) | $2^0\ [1^0, 0]$; $2^3\ [1^0, 5.5]$; $2^{4.5}\ [1^{4.5}, 7]$ |
> | 3 (item 3: 3.5, 2) | $3^0\ [2^0, 0]$; $3^2\ [2^0, 3.5]$; $3^3\ [2^3, 5.5]$; $3^{4.5}\ [2^{4.5}, 7]$; $3^5\ [2^3, 9]$; $3^{6.5}\ [2^{4.5}, 10.5]$ |
> | 4 (item 4: 5.5, 3) | $4^0\ [3^0, 0]$; $4^2\ [3^2, 3.5]$; $4^3$: tie, $[3^3, 5.5]$ or $[3^0, 5.5]$; $4^{4.5}\ [3^{4.5}, 7]$; $4^5$: tie, $[3^5, 9]$ or $[3^2, 9]$; $4^6\ [3^3, 11]$; $4^{6.5}\ [3^{6.5}, 10.5]$ |
> | $t$ | $[4^6, 11]$ |
>
> Trace back: $t \leftarrow 4^6 \leftarrow 3^3 \leftarrow 2^3 \leftarrow 1^0 \leftarrow s$, so take items 2 and 4: $x = (0, 1, 0, 1)$, weight 6, value 11. The two ties don't matter: either predecessor is a best way to reach that state, and neither state is on the optimal path. Greedy (order 2, 4, 3, 1) finds the same solution here.

- **Every MAP 1 since 2022.** The two 2025 questions are worked in section 4 (paper pages: [[map1-2025-10-03#Q5|October 2025]], [[map1-redo-2025-11-05#Q5|November 2025 re-do]]). The other six follow, oldest first (paper pages: [[map1-2022-10-17#II.2|October 2022]], [[map1-redo-2022-11-14#II.2|November 2022 re-do]], [[map1-2023-10-11#II.2|October 2023]], [[map1-redo-2023-11-06#II.2|November 2023 re-do]], [[map1-2024-10-04#II.2|October 2024]], [[map1-redo-2024-11-06#II.2|November 2024 re-do]]); their official answers are the ticked boxes in the scans.

> [!question] October 2022 MAP 1, question II.2 (2.5 points)
> Values 8, 10, 2, 5; weights 2, 4, 1, 3; capacity 5. What is the label of state $4^3$?
> (a) $[3^0, 5]$ (b) $[4^3, 15]$ (c) $[3^3, 15]$ (d) $[3^3, 10]$

> [!success]- Official answer
>
> *Source: [EXAMS p215]*
>
> **Answer: (d)**, $[3^3, 10]$. *Why (Claude):* two arcs enter $4^3$: a skip arc from $3^3$ and a take arc (item 4) from $3^0$. Only items 1 and 3 reach $3^3$, worth $8 + 2 = 10$, so skipping gives 10, while taking item 4 from $3^0$ gives $0 + 5 = 5$. (a) is the losing candidate, (b) names the state as its own predecessor, and no choice that uses 3 units is worth 15.

> [!question] November 2022 MAP 1 re-do, question II.2 (2.5 points)
> Values 5, 2, 6, 7; weights 2, 4, 1, 3; capacity 5. What is the label of state $4^4$?
> (a) $[3^0, 13]$ (b) $[3^1, 13]$ (c) $[3^4, 13]$ (d) $[3^4, 2]$

> [!success]- Official answer
>
> *Source: [EXAMS p227]*
>
> **Answer: (b)**, $[3^1, 13]$. *Why (Claude):* skipping from $3^4$ (item 2 alone) gives 2; taking item 4 from $3^1$ (item 3 alone, worth 6) gives $6 + 7 = 13$. So the take arc wins. (d) is the losing candidate, and taking item 4 from $3^0$ would land on $4^3$, not $4^4$.

> [!question] October 2023 MAP 1, question II.2 (2 points)
> Values 7, 9, 1, 4; weights 2, 4, 1, 3; capacity 5. What is the label of state $4^4$?
> (a) $[3^4, 9]$ (b) $[3^4, 13]$ (c) $[3^1, 5]$ (d) $[3^1, 9]$

> [!success]- Official answer
>
> *Source: [EXAMS p239]*
>
> **Answer: (a)**, $[3^4, 9]$. *Why (Claude):* the same two arcs as in the 2022 re-do, but now skipping from $3^4$ (item 2 alone, worth 9) beats taking item 4 from $3^1$ (item 3 alone, $1 + 4 = 5$). (c) is the losing candidate. Same weights, different winner: always compute.

> [!question] November 2023 MAP 1 re-do, question II.2 (2 points)
> The same instance as October 2023. What is the label of $t$?
> (a) $[4^5, 12]$ (b) $[4^5, 11]$ (c) $[4^4, 9]$ (d) $[4^4, 11]$

> [!success]- Official answer
>
> *Source: [EXAMS p244]*
>
> **Answer: (b)**, $[4^5, 11]$. *Why (Claude):* the last layer's values are 0, 1, 7, 8, 9 and 11 for $4^0$ to $4^5$. $4^5$ gets $[3^2, 11]$: items 1 and 4 ($7 + 4$) beat items 2 and 3 ($9 + 1 = 10$). The best is 11, at $4^5$.

> [!question] October 2024 MAP 1, question II.2 (2 points)
> Values 8, 3, 4, 3; weights 4, 2, 2, 3; capacity 5. Which path is optimal?
>
> - (a) $s \to 1^4 \to 2^4 \to 3^4 \to 4^4 \to t$
> - (b) $s \to 1^0 \to 2^2 \to 3^4 \to 4^4 \to t$
> - (c) $s \to 1^0 \to 2^0 \to 3^2 \to 4^5 \to t$
> - (d) $s \to 1^0 \to 2^0 \to 3^0 \to 4^3 \to t$

> [!success]- Official answer
>
> *Source: [EXAMS p259]*
>
> **Answer: (a).** *Why (Claude):* decode the options. (a) is item 1 alone, worth 8; (b) is items 2 and 3, worth 7; (c) is items 3 and 4, worth 7; (d) is item 4 alone, worth 3. Nothing fits beside item 1 ($4 + 2 > 5$), and it still wins.

> [!question] November 2024 MAP 1 re-do, question II.2 (2 points)
> Values 6, 3, 4, 2; the same weights, capacity and four options as October 2024. Which path is optimal?

> [!success]- Official answer
>
> *Source: [EXAMS p264]*
>
> **Answer: (b).** *Why (Claude):* (a) is worth 6, (b) $3 + 4 = 7$, (c) $4 + 2 = 6$ and (d) 2. Same paths as a month earlier, new values, new answer: decode, don't memorise.

- **Older full questions.** Solve them completely by dynamic programming, then compare.

> [!question] Two full solves and a statement question
> 1. December 2012 2nd partial, question 2.2 (3.5 points): values 9, 8, 5, 6; weights 1, 4, 2, 3; capacity 5.
> 2. December 2015 2nd partial, question 2.2 (4 points): values 5, 6, 8, 9; weights 4, 1, 3, 3; capacity 5.
> 3. [[final-2022-02-23#II.5|February 2022 exam, question II.5]] (1 point): when a knapsack is solved by dynamic programming, (a) the objects don't help to define the process, (b) the states of each layer are defined with the number of objects, (c) dynamic programming can't solve the problem, or (d) all are wrong?

> [!success]- Official answers
>
> *Source: [EXAMS p12, p97, p207]*
>
> 1. The typed answer labels the whole network and ends with $t = [4^5, 17]$: take items 1 and 2, weight 5, value 17. *Claude's check:* a script reproduces every label in the official network.
> 2. The handwritten answer ends with $t = [4^4, 15]$: $x = (0, 1, 0, 1)$, value 15. It draws all six states 0–5 in every layer and crosses out the unreachable ones, which is a tidy way to work on paper.
> 3. **(b).** *Claude's note:* read it as "the layers are defined by the objects", one layer per object. Inside a layer the states are the capacities used, so the official wording is loose.

- **Bi-objective version (MAP 2).** [[l15-multi-objective-optimisation#10. Bi-objective knapsack: dynamic programming with several labels|Chapter 15]] reuses this chapter's example with a second value per item. Each arc then carries a pair of values, and a state can keep several labels [W1112 p34–35]. The 2022 and 2025 MAP 2s ask for such labels, for example [[map2-2025-10-20#Q7|October 2025 Q7]] and [[map2-redo-2025-11-05#Q7|its re-do]] [EXAMS p287], [EXAMS p299].

## Slide map

| Section | Slides and papers (PDF pages) |
|---|---|
| 1. The enumeration tree | W56 p19–22 |
| 2. The layered network | W56 p23–24 · EXAMS p291 |
| 3. Labels | W56 p23–24 · EXAMS p215, p227, p239, p244 |
| 4. Which path is optimal? | EXAMS p277, p279, p289, p291–292 · also p259, p264 |
| 5. The greedy heuristic | LS p4–5, p7–8 · EXR p2 · EXAMS p299 |
| Putting it together | EXR p2 · LS p8 · EXAMS p215 |
| Practice | EXR p2 · EXAMS p12, p97, p207, p215, p227, p239, p244, p259, p264, p287 · W1112 p34–35 |
| Skipped (see What to skip) | W56 p1–18, p25–26 · LS p9–23 |
