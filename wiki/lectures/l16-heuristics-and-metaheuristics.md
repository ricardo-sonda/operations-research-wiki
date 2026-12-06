---
title: "Chapter 16 · Heuristics and metaheuristics"
type: lecture
chapter: 16
sources: [LS, W1314, EXR, EXAMS]
map: 2
tier: must
hours: 2.5
topics: []
tags: [lecture, heuristics, metaheuristics]
updated: 2026-12-06
---

> [!abstract] In this chapter
> How to find good solutions fast when exact methods are too slow: build one from scratch, improve it by looking at its neighbours, and escape dead ends with simulated annealing, tabu search or a genetic algorithm. MAP 2: six of the eight MAP 2s from 2022 to 2025 had a heuristics group, worth 3–4.5 of the 20 points. Time: about 2.5 hours.

## Before you start

- **[[l09-knapsack-and-dynamic-programming#5. A preview the greedy heuristic|Chapter 9, section 5]]:** the knapsack problem and the greedy heuristic. Most MAP heuristics questions use a knapsack.
- **[[l07-building-milp-models#6. Tours the travelling salesperson|Chapter 7, section 6]]:** the travelling salesperson problem (TSP), the other running example.

## What you'll be able to do

- Build the nearest-neighbour tour from a given city, reading an asymmetric cost matrix the right way round.
- List every neighbour of a knapsack solution under the add-one, remove-or-add and swap neighbourhoods, and say whether the solution is a local optimum.
- Tick the correct statements about constructive heuristics, improvement heuristics, metaheuristics, intensification and diversification.
- Compute a simulated-annealing acceptance probability, apply crossover and mutation to bit strings, and write a number in Gray code.

## 1. Why heuristics: good answers in reasonable time

Branch-and-bound (Chapter 10) and dynamic programming ([[l09-knapsack-and-dynamic-programming|Chapter 9]]) always return a proven optimum. The catch is time. A TSP with $n$ cities has $(n-1)!/2$ different round trips: 181,440 for 10 cities, and about $1.5 \times 10^{64}$ for 51 cities. Past a certain size, no exact method finishes, so you settle for a very good answer found quickly.

An algorithm that finds feasible solutions without promising the best one is a **heuristic**. Its opposite is an **exact method**: one that provably reaches an optimal solution in a finite (possibly huge) number of steps. A heuristic's answer is still useful as a bound: in a maximisation problem its value is a lower bound on the optimum, in a minimisation problem an upper bound.

The course sorts heuristics into four kinds. Only the first three are examined:

| Kind | Starts from | Does what | Example in this chapter |
|---|---|---|---|
| constructive heuristic | nothing | builds one feasible solution piece by piece | greedy knapsack, nearest neighbour |
| improvement heuristic | a feasible solution | changes it step by step while it gets better, until it reaches a local optimum | local search (sections 3–4) |
| metaheuristic | a feasible solution or a population | a general strategy that guides a heuristic past local optima | simulated annealing, tabu search, genetic algorithms |
| math-heuristic | (not taught) | mixes heuristics with exact methods | none |

A **constructive heuristic** starts from an empty solution and adds parts until it's complete; parts placed earlier are never changed. An **improvement heuristic** starts from a complete feasible solution and keeps replacing it with a better one nearby. Section 4 makes "nearby" precise.

**What just happened.** Exact methods guarantee the optimum but can take forever; heuristics give feasible solutions fast with no guarantee. The common confusion: a heuristic's solution is always *feasible*, never "approximately feasible".

> [!question]- Check yourself: a constructive heuristic is an algorithm that (a) finds an optimal solution from scratch, (b) finds an optimal solution from a feasible one, (c) finds a feasible solution from another feasible one, (d) finds a feasible solution from scratch?
> (d), the ticked box in the October 2023 MAP 2 [EXAMS p250]. (a) and (b) promise optimality, which no heuristic does; (c) describes an improvement heuristic.

**How the MAP asks this:** a definitions MCQ in most heuristics groups, for example "compared with exact methods, metaheuristics…" (ticked: they find feasible solutions for large problems) [EXAMS p276].

*Sources: [LS p4–5], [W1314 p5, p11, p25]*

## 2. Building a solution from scratch: constructive heuristics

You already know one constructive heuristic: the greedy knapsack heuristic of [[l09-knapsack-and-dynamic-programming#5. A preview the greedy heuristic|Chapter 9]], which adds items in decreasing value-to-weight order, and its improved version, which skips items that don't fit instead of stopping. The TSP has its own natural one: always drive to the closest place you haven't visited yet.

That rule is the **nearest neighbour heuristic**:

1. Start the tour at the given city $i$.
2. Among the cities not yet visited, find the city $j$ with the smallest cost $c_{ij}$ from the current city $i$.
3. Add $j$ to the end of the tour and make it the current city.
4. Repeat until every city is in the tour, then return to the start.

Here $c_{ij}$ is the cost of travelling from $i$ to $j$: the entry in *row $i$, column $j$* of the cost matrix. Starting from a different city can give a different tour.

### Worked example: the October 2025 MAP 2, question 8

Five locations, start at location 2, costs (row = from, column = to):

| from \ to | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 0 | 9 | 11 | 11 | 10 |
| **2** | 8 | 0 | 9 | 6 | 5 |
| **3** | 10 | 7 | 0 | 8 | 9 |
| **4** | 8 | 9 | 10 | 0 | 7 |
| **5** | 9 | 6 | 8 | 5 | 0 |

The matrix isn't symmetric ($c_{12} = 9$ but $c_{21} = 8$), so read rows, never columns.

- **At 2.** Row 2, unvisited 1, 3, 4, 5: costs 8, 9, 6, **5**. Go to 5.
- **At 5.** Row 5, unvisited 1, 3, 4: costs 9, 8, **5**. Go to 4.
- **At 4.** Row 4, unvisited 1, 3: costs **8**, 10. Go to 1.
- **At 1.** Only 3 is left. Go to 3, then back to 2.

The tour is $(2, 5, 4, 1, 3)$: option (a), the official answer [EXAMS p283]. Its cost is $5 + 5 + 8 + 11 + 7 = 36$ (Claude; not asked).

**What just happened.** Each step looks only at the current row and takes the cheapest unvisited city. The usual mistake is reading the matrix by columns. Here that gives $(2, 5, 4, 3, 1)$, option (b), which is why it's offered.

> [!question]- Check yourself: build the nearest-neighbour tour from city 1 for the symmetric costs $c_{12} = 5$, $c_{13} = 8$, $c_{14} = 3$, $c_{15} = 10$, $c_{23} = 7$, $c_{24} = 11$, $c_{25} = 9$, $c_{34} = 4$, $c_{35} = 13$, $c_{45} = 1$.
> From 1 the cheapest is 4 (cost 3). From 4: 5 (cost 1). From 5: 2 (cost 9, against 13 for city 3). Then 3, and back to 1. Tour $(1, 4, 5, 2, 3)$, cost $3 + 1 + 9 + 7 + 8 = 28$. This is the course's own example; the cost is Claude's.

**How the MAP asks this:** "the nearest-neighbour tour from location $k$ is…", four tours to choose from (October 2025 Q8 above; November 2023 re-do III.1).

*Sources: [LS p7–10], [W1314 p11]*

## 3. Neighbourhoods: which solutions are next door

To improve a solution step by step you need a rule for "small change". That rule is a **neighbourhood**: for each feasible solution $x$, it gives the set $V(x)$ of feasible solutions you can reach from $x$ in one move. Each member of $V(x)$ is a neighbour of $x$. In this course $V(x)$ also contains $x$ itself, and the official MAP answers list $x$ first.

For the TSP, the course's neighbourhood $V^2(x)$ swaps the positions of two cities. From $s = (1, 2, 3, 4)$ the six swaps give:

| Swap | 1↔2 | 1↔3 | 1↔4 | 2↔3 | 2↔4 | 3↔4 |
|---|---|---|---|---|---|---|
| Neighbour | (2,1,3,4) | (3,2,1,4) | (4,2,3,1) | (1,3,2,4) | (1,4,3,2) | (1,2,4,3) |

With $s$ itself that's 7 solutions. In general $V^2(x)$ has $n(n-1)/2 + 1$ members, one per pair of cities plus $x$.

For a knapsack, a solution is a 0-1 vector ($x_j = 1$ if item $j$ is in the bag), and the MAPs use three neighbourhoods:

| Neighbourhood | One move | Asked in |
|---|---|---|
| add one | put in one item that is not in the bag | Nov 2023 re-do III.2, Oct 2025 Q9 |
| remove or add | take out one item, **or** put in one item | Oct 2023 III.1 |
| swap | take out one item **and** put in a different one | 2022 re-do IV.1, 2024 re-do III.3, Nov 2025 Q9 |

A neighbour must be feasible, so any move that overflows the bag is crossed out.

### The method

1. Write the weight and value of $x$.
2. List every move the neighbourhood allows, in a fixed order (item 1 first).
3. Compute each candidate's weight and cross out those over the capacity.
4. Answer with $x$ itself plus the surviving candidates.

### Worked example: the November 2025 MAP 2 re-do, question 9

Six items with values 4, 5, 10, 2, 6, 3 and weights 4, 4, 3, 6, 2, 1; capacity 9. Swap neighbourhood; list all neighbours of $x = (0, 0, 1, 1, 0, 0)$.

**Step 1.** Items 3 and 4 are in: weight $3 + 6 = 9$, value $10 + 2 = 12$. **Step 2.** Remove item 3 or item 4, then add one of items 1, 2, 5, 6: eight candidates.

| Remove | Add | Weight | Feasible? | Neighbour | Value |
|---|---|---|---|---|---|
| 3 | 1 | 6 + 4 = 10 | no | | |
| 3 | 2 | 6 + 4 = 10 | no | | |
| 3 | 5 | 6 + 2 = 8 | yes | (0,0,0,1,1,0) | 8 |
| 3 | 6 | 6 + 1 = 7 | yes | (0,0,0,1,0,1) | 5 |
| 4 | 1 | 3 + 4 = 7 | yes | (1,0,1,0,0,0) | 14 |
| 4 | 2 | 3 + 4 = 7 | yes | (0,1,1,0,0,0) | 15 |
| 4 | 5 | 3 + 2 = 5 | yes | (0,0,1,0,1,0) | 16 |
| 4 | 6 | 3 + 1 = 4 | yes | (0,0,1,0,0,1) | 13 |

The "Weight" column starts from what is left after the removal: 6 without item 3, 3 without item 4. **Answer:** $(0,0,1,1,0,0)$ itself and the six feasible rows. That is exactly the official handwritten list [EXAMS p300]. The values aren't asked; they're for section 4.

**What just happened.** A neighbourhood question is bookkeeping: generate every move, check capacity, list the survivors. The most common slip is mixing up the neighbourhoods: "swap" keeps the number of items fixed, "remove or add" changes it by exactly one.

> [!question]- Check yourself: five items, values 5, 3, 7, 9, 2, weights 4, 3, 2, 8, 5, capacity 15. List all neighbours of $(1, 0, 0, 1, 0)$ under remove-or-add.
> $x$ weighs $4 + 8 = 12$. Remove item 1: $(0,0,0,1,0)$. Remove item 4: $(1,0,0,0,0)$. Add item 2: weight 15, fits: $(1,1,0,1,0)$. Add item 3: weight 14: $(1,0,1,1,0)$. Add item 5: weight 17, too heavy. So $x$ plus four neighbours, as in the official answer of the October 2023 MAP 2, III.1 [EXAMS p250].

**How the MAP asks this:** an open 1.5–2-point question, "indicate all neighbours of solution …", in every heuristics group since 2022 [EXAMS p235, p250, p255, p276, p288, p300].

*Sources: [LS p12, p14, p22]*

## 4. Local search and local optima

**Local search** is the simplest improvement heuristic: look at all neighbours of the current solution, move to the best one if it's better, and stop when none is. In the course's TSP version:

1. Build a starting solution $s$ (for example with nearest neighbour).
2. Find the best solution $s'$ in $V^2(s)$.
3. If $s' = s$, stop. Otherwise set $s = s'$ and go back to step 2.

Because $s$ itself is in $V^2(s)$, "the best neighbour is $s$" means no neighbour beats it.

Where it stops is a **local optimum**: a solution at least as good as every one of its neighbours. For a maximisation problem with objective $c$, $y$ is a local optimum when $c(y) \ge c(x)$ for every $x$ in $V(y)$; for minimisation, flip the inequality. A **global optimum** is at least as good as *every* feasible solution, the thing exact methods find.

![[l16-landscape.svg]]
*Claude's sketch: neighbours sit next to each other on the horizontal axis. Local search slides downhill and gets stuck in the orange dip, although a better valley exists further right.*

A neighbourhood is **exact** if every local optimum it produces is also a global optimum. For the TSP, $V^2$ is not exact once there are 4 or more cities, so local search with it gives no guarantee. Bigger neighbourhoods find better local optima but take longer to search: $V^2$ has about $n^2$ members, $V^3$ about $n^3$.

### Worked example: the October 2025 MAP 2, question 9

The same six items (values 4, 5, 10, 2, 6, 3; weights 4, 4, 3, 6, 2, 1), now with capacity 12. Add-one neighbourhood. List the neighbours of $x = (0, 1, 1, 0, 1, 0)$; is it a local optimum?

- $x$ holds items 2, 3, 5: weight $4 + 3 + 2 = 9$, value $5 + 10 + 6 = 21$. Room left: $12 - 9 = 3$.
- Add item 1 (weight 4): too heavy. Add item 4 (weight 6): too heavy. Add item 6 (weight 1): fits, giving $(0, 1, 1, 0, 1, 1)$ with value $21 + 3 = 24$.
- The neighbours are $x$ itself and $(0, 1, 1, 0, 1, 1)$. Since $24 > 21$, a neighbour is better, so $x$ is **not** a local optimum.

That is the official handwritten answer [EXAMS p288].

### A local search run on a TSP (Claude's example)

Take the nearest-neighbour tour $(1, 4, 5, 2, 3)$ of section 2's check question, cost 28, and search $V^2$ (minimise):

| Swap | 1↔4 | 1↔5 | 1↔2 | 1↔3 | 4↔5 | 4↔2 | 4↔3 | 5↔2 | 5↔3 | 2↔3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cost | 33 | 29 | 37 | **27** | 37 | **27** | 44 | 44 | 33 | 29 |

The best neighbour costs 27. (Swaps 1↔3 and 4↔2 tie because they give the same round trip, once in each direction.) Move to $(1, 2, 5, 4, 3)$. Its ten swaps cost 27, 34, 42, 28, 42, 28, 38, 38, 27, 34: none below 27, so it is a local optimum. Trying all 12 tours confirms 27 is also the global optimum here, but local search alone couldn't have told you that.

**What just happened.** Local search climbs to the best neighbour until no neighbour is better. It always stops at a local optimum, and whether that is global depends on the neighbourhood and the luck of the start. In MAP answers, compare values *and* say which neighbour is better.

> [!question]- Check yourself: is $(0, 0, 1, 1, 0, 0)$ from section 3's worked example (value 12) a local optimum for the swap neighbourhood?
> No. Four of its neighbours are better (values 14, 15, 16 and 13), the best being $(0, 0, 1, 0, 1, 0)$ with value 16. (Claude; the re-do didn't ask.)

**How the MAP asks this:** "is this solution a local optimum? Justify", added to a neighbourhood question (October 2025 Q9 above).

*Sources: [LS p13, p15–16, p22–23]*

## 5. Escaping local optima: metaheuristics

Local search stops at the first dip it finds. The simplest fix is **iterated local search**: run local search, then shake the local optimum and run local search again from there, many times, keeping the best solution seen. The shake is a **perturbation**: a few random moves that break the structure of the local optimum while keeping it feasible, such as swapping two random cities several times.

Iterated local search is one example of a **metaheuristic**: a high-level, problem-independent framework of strategies for building heuristics. "Meta" means one level up: it doesn't solve a problem by itself, it tells a local search how to behave. Each metaheuristic escapes local optima its own way:

| Metaheuristic | How it escapes | Section |
|---|---|---|
| iterated local search | restarts from perturbed local optima | this one |
| simulated annealing | sometimes accepts a worse neighbour | 6 |
| tabu search | forbids recent moves for a number of iterations | 7 |
| genetic algorithm | combines solutions of a whole population | 8 |

Many metaheuristics use randomness, but not all: tabu search can be fully deterministic. And like every heuristic, none guarantees a global optimum.

A good metaheuristic balances two forces. **Intensification** (also called exploitation) searches a small promising area thoroughly, typically by local search. **Diversification** (exploration) sends the search to unexplored areas of the solution space. Too much intensification gets stuck in one dip; too much diversification wanders without settling.

| | Intensification | Diversification |
|---|---|---|
| simulated annealing | improving moves | accepting worse moves, restarts |
| tabu search | local hill-climbing moves | the tabu list, elite solutions |
| evolutionary computation (genetic algorithms) | mutation, the population converging | recombination (crossover) |

### Worked example: the November 2025 MAP 2 re-do, question 8

Which statements are correct? (a) Constructive heuristics build a feasible solution from scratch. (b) Metaheuristics are purely random algorithms. (c) Metaheuristics guarantee global optimality. (d) Improvement heuristics modify an existing solution to potentially find a worse one.

- (a) True: the definition from section 1.
- (b) False: most use randomness, but some are deterministic.
- (c) False: they are heuristics, so there's no guarantee.
- (d) False: an improvement heuristic changes a solution to find a *better* one.

Official answer: (a) only [EXAMS p295].

**What just happened.** A metaheuristic is a strategy on top of local search that lets it leave local optima. MAP statements test the definitions word by word, so watch for "purely", "guarantee" and "worse".

> [!question]- Check yourself: which are correct? (a) Diversification is looking for different areas of the unexplored search space. (b) Intensification is looking for different areas of the unexplored search space. (c) Diversification is searching in a particular small promising area. (d) Intensification is searching in a particular small promising area.
> (a) and (d), the ticked boxes of the November 2023 MAP 2 re-do, III.3 [EXAMS p255]. (b) and (c) swap the two definitions.

**How the MAP asks this:** a 1.5–2-point statements MCQ (November 2025 re-do Q8 above; November 2023 re-do III.3).

*Sources: [LS p17–20], [W1314 p6–7, p23, p26]*

## 6. Simulated annealing

When a blacksmith cools hot metal slowly, its atoms settle into a strong, low-energy arrangement; cooling it fast leaves defects. **Simulated annealing** copies this. Early on, while the "temperature" is high, it often accepts worse neighbours, which lets it jump out of dips. As the temperature falls it accepts them less and less, and in the end it behaves like plain local search.

### The move rule

For a minimisation problem (like the TSP), write $z_c$ for the objective value of the current solution, $z_p$ for that of a candidate neighbour, and $T > 0$ for the **temperature**, the parameter that sets how willing the search is to accept a worse candidate. Each iteration:

1. Pick one neighbour of the current solution *at random*: the candidate.
2. If $z_p \le z_c$ (not worse), accept it: it becomes the current solution.
3. If $z_p > z_c$ (worse), accept it with probability

$$
P(\text{accept}) = e^{y}, \qquad y = \frac{z_c - z_p}{T}.
$$

In words: when the candidate is worse, $z_c - z_p$ is negative, so $y < 0$ and $P$ lies between 0 and 1. A slightly worse candidate or a high temperature gives $P$ close to 1; a much worse one or a low temperature gives $P$ close to 0. To decide, draw a random number between 0 and 1 and accept if it is below $P$.

### The rest of the algorithm

- **Start:** any feasible solution.
- **Temperature schedule:** lower $T$ after a fixed number of iterations. The course's TSP example uses five temperatures: $T_1 = 0.2\,z_c$ for the starting solution, then halve it each time.
- **Stop:** after the planned iterations at the lowest temperature, and return the best solution seen.

The starting tour costs 69, so $T_1 = 0.2 \times 69 = 13.8$, then $T_2 = 6.9$, $T_3 = 3.45$, $T_4 = 1.725$, $T_5 = 0.8625$, with five iterations at each.

### The TSP neighbourhood: sub-tour reversal

A **sub-tour reversal** picks a stretch of consecutive cities in the tour and reverses their order. Number the positions in the tour (slots) 1 to 7, with the depot fixed in slot 1. Reversing slots 3–4 of $1-2-\underline{3-4}-5-6-7-1$ gives $1-2-\underline{4-3}-5-6-7-1$.

With symmetric distances only two links change: you cut the two links at the ends of the stretch and reconnect them crosswise. That makes the new cost quick to compute. On section 2's five-city tour $(1, 4, 5, 2, 3)$ of cost 28, reversing the stretch 5–2 cuts links 4–5 (cost 1) and 2–3 (cost 7) and adds 4–2 (cost 11) and 5–3 (cost 13). New cost $28 - 1 - 7 + 11 + 13 = 44$ (Claude's example).

### Worked example: the course's seven-city TSP

The distances come from a seven-city road network (not reproduced here; the example's tour costs are enough).

**Move 1.** Current tour $1-2-3-4-5-6-7-1$, $z_c = 69$, $T = 13.8$. The start slot is drawn from slots 2–6, each with probability 0.2; the random number 0.2779 falls in $[0.2, 0.4)$, so the stretch starts in slot 3. The end slot is drawn from slots 4–7, each with probability 0.25; 0.0461 falls in $[0, 0.25)$, so it ends in slot 4. Reverse 3–4: $1-2-4-3-5-6-7-1$, $z_p = 65$. Since $65 \le 69$, accept.

**Move 2.** Reversing 2–4–3–5 would need links 1–5 and 2–6, which the network doesn't have. The candidate is infeasible, so draw again. Reversing 3–5–6 gives $1-2-4-6-5-3-7-1$, $z_p = 64$: better, accept.

**Move 3.** Reversing 3–7 gives $1-2-4-6-5-7-3-1$, $z_p = 66 > 64$: worse. Compute

$$
y = \frac{64 - 66}{13.8} = -0.1449, \qquad P(\text{accept}) = e^{-0.1449} = 0.865.
$$

If the next random number is below 0.865, the worse tour becomes the current one. The same move gets rarer as the search cools:

| $T$ | 13.8 | 6.9 | 3.45 | 1.725 | 0.8625 |
|---|---|---|---|---|---|
| $P$ for $z_p - z_c = 2$ | 0.865 | 0.748 | 0.560 | 0.314 | 0.098 |

![[l16-sa-acceptance.svg]]
*Claude's plot of $P = e^{-(z_p - z_c)/T}$ for the five temperatures of the example.*

> [!tip] Claude's take: flip the sign when you maximise
> The course writes the rule for minimisation. For a maximisation problem (a knapsack), "worse" means $z_p < z_c$, and you accept a worse candidate with probability $e^{(z_p - z_c)/T}$. The 2013 official answer [EXAMS p46] keeps the minimisation formula on a maximisation knapsack: it computes $P = e^{-1} = 0.368$ for a move from 100 to 120, which is an improvement and should be accepted outright. Its conclusion (accept) is right; the calculation shouldn't be there.

**What just happened.** Simulated annealing is local search with a random neighbour and a soft rule for worse moves, $P = e^{(z_c - z_p)/T}$, made stricter as $T$ falls. The common mistake is applying the probability to an improving move.

> [!question]- Check yourself: at $T = 6.9$ the current tour costs 65 and the candidate 69. What is the acceptance probability, and is the candidate accepted if the random number is 0.62?
> $y = (65 - 69)/6.9 = -0.5797$, so $P = e^{-0.5797} = 0.560$. Since $0.62 > 0.560$, the candidate is rejected and the current tour stays.

**How the MAP asks this:** since 2021 only as statements about simulated annealing and tabu search [EXAMS p191]. Older papers asked for an essay: how would you use simulated annealing on a knapsack? A full answer gives the encoding (the 0-1 vector), the neighbourhood, the move rule, the temperature schedule and the stopping rule, plus a few iterations, as the 2013 answer does.

*Sources: [W1314 p7, p14, p33–39]*

## 7. Tabu search

Simulated annealing escapes by luck. **Tabu search** escapes deliberately: at every iteration it moves to the best neighbour, even if that neighbour is worse than the current solution. On its own that would just bounce back into the dip it left, so it keeps a memory. The **tabu list** records recent moves and forbids undoing them for a set number of iterations.

1. Start from a feasible solution with an empty tabu list.
2. Move to the best neighbour that the tabu list allows, better or not.
3. Add the move to the tabu list (and drop moves older than the tabu length).
4. Repeat until a stopping rule; return the best solution seen.

### Worked example (Claude's example)

Chapter 9's exercise 1(a): values 8, 10, 2, 5, 7, weights 2, 4, 1, 3, 5, capacity 5. A move puts one item in or takes one out. The item just moved is tabu for one iteration. Start from the empty bag.

| It. | From (value) | Allowed feasible moves → value | Move to | Tabu next |
|---|---|---|---|---|
| 1 | (0,0,0,0,0) (0) | add 1 → 8, add 2 → **10**, add 3 → 2, add 4 → 5, add 5 → 7 | (0,1,0,0,0) | item 2 |
| 2 | (0,1,0,0,0) (10) | add 3 → **12** (the others overflow) | (0,1,1,0,0) | item 3 |
| 3 | (0,1,1,0,0) (12) | remove 2 → **2** | (0,0,1,0,0) | item 2 |
| 4 | (0,0,1,0,0) (2) | add 1 → **10**, remove 3 → 0, add 4 → 7 | (1,0,1,0,0) | item 1 |
| 5 | (1,0,1,0,0) (10) | remove 3 → **8** | (1,0,0,0,0) | item 3 |
| 6 | (1,0,0,0,0) (8) | remove 1 → 0, add 4 → **13** | (1,0,0,1,0) | item 4 |

At iteration 3 the bag $(0,1,1,0,0)$ is a local optimum: every allowed change is worse or overflows. Plain local search would stop there with 12. Tabu search accepts a drop to 2 and climbs to 13, the true optimum found in Chapter 9.

**What just happened.** Tabu search always takes the best allowed move, so worse moves happen whenever the solution is a local optimum, and the tabu list prevents cycling straight back. The 2014 official outline sums it up the same way: pick the best neighbour in $N(x)$ (the metaheuristics deck writes the neighbourhood as $N(x)$ instead of $V(x)$), keep a tabu list.

> [!question]- Check yourself: at iteration 4, what would happen without the tabu list?
> Adding item 2 back gives 12, the best move, so the search returns to $(0,1,1,0,0)$. From there the best move is again "remove 2", and the search cycles between 12 and 2 forever.

**How the MAP asks this:** statements such as "simulated annealing and tabu search are two metaheuristics that use local search procedures" (ticked in 2021) [EXAMS p191].

*Sources: [W1314 p13, p15, p26], [LS p18], [EXAMS p58]*

## 8. Genetic algorithms

A **genetic algorithm** borrows from biological evolution: keep a whole set of solutions, let the good ones "breed", and let the next generation inherit their best parts. It belongs to evolutionary computation, and it comes with its own vocabulary:

- An **individual** is one candidate solution. A **population** is a set of individuals.
- The **fitness** of an individual is its quality, usually its objective value.
- Parents are the individuals chosen to breed; children (offspring) are the new solutions made from them.
- A **chromosome** is a solution written as a fixed-length vector; each slot in it is a gene. For a knapsack, the chromosome is simply the 0-1 vector.
- A **generation** is one cycle: assess fitness, breed, form the new population.

Breeding uses two operators. **Crossover** takes two parents and swaps sections of them: cut both after the same position and exchange the tails. Parents $(10|10)$ and $(00|11)$, cut after position 2, give children $(10|11) = (1011)$ and $(00|10) = (0010)$. **Mutation** makes a small random change to one individual: flip one bit. Mutating position 2 of $(0110)$ gives $(0010)$.

The framework: create and evaluate an initial population; then repeat crossover, mutation and evaluation, and build the new population from the old one and the children.

### Worked example: the December 2012 second partial, question 4.1

Maximise $4x_1 + x_2 + 5x_3 + 6x_4 + 9x_5 + 8x_6$ subject to $3x_1 + 2x_2 + x_3 + 4x_4 + 5x_5 + 2x_6 \le 11$, $x_j \in \{0,1\}$. Make a population of 8, pick the 3 best parents, form 6 children, mutate 2, and form the next generation, keeping everything feasible. The official answer [EXAMS p16]:

**Population.** 111000 (10), 101010 (18), 010101 (15), 000101 (14), 011100 (12), 001100 (11), 110001 (13), 011000 (6). Fitness in brackets; all weigh at most 11.

**Parents.** The three best: 101010 (18), 010101 (15), 000101 (14).

**Crossover.** Each pair is cut after position 3 (Claude's reading; the answer only lists the children):

| Parents | Children (fitness) |
|---|---|
| 101\|010 and 010\|101 | 101101 (23), 010010 (10) |
| 101\|010 and 000\|101 | 101101 (23), 000010 (9) |
| 010\|101 and 000\|101 | 010101 (15), 000101 (14) |

**Mutation.** Flip position 3 of the last two children: 011101 (20) and 001101 (19). Both still fit (weights 9 and 7).

**Next generation.** The 8 best distinct individuals: 101101 (23), 011101 (20), 001101 (19), 101010 (18), 010101 (15), 000101 (14), 110001 (13), 011100 (12). The best fitness jumped from 18 to 23 in one generation.

**What just happened.** Crossover mixed the first half of one good parent with the second half of another (101 + 101 = 23), and mutation added a new item. The common confusion is the two names: crossover needs two parents, mutation one.

> [!question]- Check yourself: exercise 22 (values 3, 4, 5, 5, 9, 2; weights 3, 5, 1, 3, 7, 4; capacity 11). Cross $(1,0,0,0,0,1)$ with $(1,1,1,0,0,0)$, the first child taking the first 3 genes from the first parent and the rest from the second. Are both children feasible?
> Children $(1,0,0,|0,0,0)$, weight 3, value 3, and $(1,1,1,|0,0,1)$, weight $3 + 5 + 1 + 4 = 13 > 11$: *infeasible*. Crossover can break feasibility, which is why the 2012 question insists every solution be feasible: such a child must be repaired or discarded. (Claude.)

**How the MAP asks this:** "taking two parents and swapping parts of them is called…" (ticked: crossover) [EXAMS p235].

*Sources: [W1314 p16–18, p21–22], [EXR p9]*

## 9. Gray code: an encoding where neighbours stay neighbours

An **encoding** is the way a solution is written as a chromosome. The plain binary encoding has a weakness, shown by the course's example: maximise $f(x) = x$ if $x \le 8$ and $f(x) = 0$ otherwise, over the integers $x = 0, 1, \dots, 15$ written with 4 bits. The best is $x = 8$. Coming from 9 is hopeless, because 9 has fitness 0 and won't be selected. Coming from 7 in binary means going from 0111 to 1000: four bits must flip at once, and a mutation flips one.

The **Gray code** fixes this: consecutive integers differ in exactly one bit. You get it from the binary vector $v = (v_1, \dots, v_p)$:

1. Copy $v$ into $w$.
2. For each position $\ell = 2, \dots, p$: if the *original* bit $v_{\ell-1}$ is 1, flip $w_\ell$.

### Worked example: the December 2015 second partial, question 4.1

Encode 8, 9 and 10 in 4-bit binary and in Gray code.

| $x$ | Binary $v$ | $\ell = 2$: $v_1$ | $\ell = 3$: $v_2$ | $\ell = 4$: $v_3$ | Gray $w$ |
|---|---|---|---|---|---|
| 8 | 1000 | 1 → flip 0 to 1 | 0 → keep 0 | 0 → keep 0 | **1100** |
| 9 | 1001 | 1 → flip 0 to 1 | 0 → keep 0 | 0 → keep 1 | **1101** |
| 10 | 1010 | 1 → flip 0 to 1 | 0 → keep 1 | 1 → flip 0 to 1 | **1111** |

These match the official answer [EXAMS p100]. And 7 = 0111 becomes 0100, so in Gray code the step from 7 to 8 is $0100 \to 1100$: one bit.

**What just happened.** Gray code keeps numbers that are close in value close in bits, so one mutation can move to the next number. The trap is flipping based on the *new* bit $w_{\ell-1}$; always look at the original $v_{\ell-1}$.

> [!question]- Check yourself: write 12 in Gray code.
> $v = 1100$. $\ell = 2$: $v_1 = 1$, flip 1 to 0. $\ell = 3$: $v_2 = 1$, flip 0 to 1. $\ell = 4$: $v_3 = 0$, keep 0. Gray code **1010**, as in the course's table.

**How the MAP asks this:** a statements MCQ; in 2021 the ticked one was "it can be obtained from the binary code" [EXAMS p191].

*Sources: [W1314 p19–20]*

## Putting it together

Exercises 17–18 chain sections 2–4: build a knapsack solution greedily, then improve it with the swap neighbourhood. Take Chapter 9's exercise 1(a): maximise $8x_1 + 10x_2 + 2x_3 + 5x_4 + 7x_5$ subject to $2x_1 + 4x_2 + x_3 + 3x_4 + 5x_5 \le 5$, $x_j \in \{0,1\}$. Try it before opening the answer.

> [!example]- Greedy, then local search (Claude's solution)
> **Constructive.** From Chapter 9, greedy gives $(1,0,0,0,0)$, value 8, and improved greedy $(1,0,1,0,0)$, value 10, weight 3.
>
> **Swap neighbours of $(1,0,1,0,0)$.** Remove item 1 (weight 1 left): add 2 → $(0,1,1,0,0)$, weight 5, value 12; add 4 → $(0,0,1,1,0)$, weight 4, value 7; add 5 → weight 6, too heavy. Remove item 3 (weight 2 left): add 2 → weight 6, too heavy; add 4 → $(1,0,0,1,0)$, weight 5, value 13; add 5 → weight 7, too heavy. Best neighbour: value 13 > 10, so improved greedy is **not** a local optimum. Move there.
>
> **Swap neighbours of $(1,0,0,1,0)$.** Remove item 1 (weight 3 left): only add 3 fits, giving $(0,0,1,1,0)$, value 7. Remove item 4 (weight 2 left): only add 3 fits, giving $(1,0,1,0,0)$, value 10. No neighbour beats 13: a **local optimum**. Chapter 9's dynamic programming shows 13 is the global optimum too.
>
> **Plain greedy.** Its solution $(1,0,0,0,0)$ isn't a local optimum either: swapping item 1 for item 2 gives value 10.

## Key takeaways

- A heuristic finds a feasible solution fast with no optimality guarantee. Constructive heuristics build from scratch; improvement heuristics change an existing solution to find a better one.
- Nearest neighbour: from the current city take the cheapest unvisited one, reading the cost matrix by *rows*.
- A neighbourhood question is bookkeeping: list every move, cross out overweight ones, and include the solution itself. Know add-one, remove-or-add and swap.
- A local optimum has no better neighbour. Unless the neighbourhood is exact, it may not be global.
- Metaheuristics guide local search out of local optima while balancing intensification (search a promising area) and diversification (explore new areas). They aren't purely random and guarantee nothing.
- Simulated annealing accepts a worse candidate with $P = e^{(z_c - z_p)/T}$ (minimisation), with $T$ falling over time. Tabu search takes the best non-tabu neighbour. Genetic algorithms breed a population with crossover (two parents) and mutation (one).
- Gray code: copy the binary vector, then flip bit $\ell$ whenever original bit $\ell - 1$ is 1. Consecutive numbers differ in one bit.

## Words to know

| Term | Meaning |
|---|---|
| heuristic | An algorithm that finds feasible solutions without guaranteeing an optimal one |
| exact method | An algorithm that provably reaches an optimal solution in finitely many steps |
| constructive heuristic | Builds one feasible solution from scratch, never changing parts already placed |
| improvement heuristic | Starts from a feasible solution and replaces it with better ones nearby until it reaches a local optimum |
| nearest neighbour heuristic | TSP rule: from the current city go to the cheapest unvisited city; return to the start at the end |
| neighbourhood | A rule giving, for each feasible solution $x$, the set $V(x)$ of feasible solutions one move away (including $x$ in this course) |
| local search | Repeatedly move to the best neighbour while it is better; stop when none is |
| local optimum | A solution at least as good as all of its neighbours |
| global optimum | A solution at least as good as every feasible solution |
| exact | Said of a neighbourhood whose local optima are all global optima |
| iterated local search | Perturb a local optimum and rerun local search, many times, keeping the best |
| perturbation | A few random moves that break up a local optimum while keeping it feasible |
| metaheuristic | A high-level, problem-independent strategy that guides a heuristic, mainly to escape local optima |
| intensification | Searching a small promising area thoroughly (exploitation) |
| diversification | Sending the search to unexplored areas of the solution space (exploration) |
| simulated annealing | Accepts a random neighbour if not worse, and a worse one with probability $e^{(z_c - z_p)/T}$ |
| temperature | The parameter $T$ of simulated annealing; lowering it makes worse moves rarer |
| sub-tour reversal | TSP move: reverse the order of a stretch of consecutive cities in the tour |
| tabu search | Moves to the best neighbour not forbidden by the tabu list, even if it's worse |
| tabu list | Recent moves that may not be undone for a set number of iterations |
| genetic algorithm | Evolves a population of solutions by selection, crossover and mutation |
| individual | One candidate solution in a genetic algorithm |
| population | The set of individuals at one point of a genetic algorithm |
| fitness | The quality of an individual, usually its objective value |
| chromosome | A solution written as a fixed-length vector; each slot is a gene |
| generation | One cycle of fitness assessment, breeding and forming the new population |
| crossover | Make children by swapping sections of two parents (for example, exchanging tails after a cut) |
| mutation | A small random change to one individual, such as flipping one bit |
| encoding | How a solution is written as a chromosome |
| Gray code | A binary encoding in which consecutive integers differ in exactly one bit |

## What to skip

- **The taxonomy of metaheuristics (eleven criteria) and the list of acronyms.** Asked once as an essay in 2017 [EXAMS p143–149], never in a MAP.
- **The genetic algorithm for the TSP.** Children built from the parents' links, and the OX crossover of exercise 23. Asked as essays in 2019 and 2020 with pointer-only official answers, never in a MAP.
- **The long run tables.** The 25-iteration table of the simulated-annealing TSP run and the population tables of the TSP genetic algorithm. Section 6 shows the three iterations worth knowing.
- **Variable neighbourhood search and math-heuristics:** named only.
- **The size formula for $V^3$.** "About $n^3$" is enough. The printed count $(n-2)(n-1)n/6 + 1$ looks too small: each triple of positions can be rearranged in two ways, so Claude counts $2 \cdot n(n-1)(n-2)/6 + 1$.

## Practice

- **The 2025 MAP 2 heuristics groups (4 points each), all worked above.** [[map2-2025-10-20#Q8|October 2025]]: Q8 in section 2, Q9 in section 4. [[map2-redo-2025-11-05#Q8|November 2025 re-do]]: Q8 in section 5, Q9 in section 3 [EXAMS p287–288, p299–300].
- **Neighbourhood lists with official answers:** [[map2-redo-2022-11-14#IV.1|2022 re-do IV.1]] (swap); [[map2-2023-10-25#III.1|October 2023 III.1]] (remove or add, section 3's check question); [[map2-redo-2023-11-06#III.2|November 2023 re-do III.2]] (add one); [[map2-redo-2024-11-06#III.3|2024 re-do III.3]] (swap) [EXAMS p235, p250, p255, p276].
- **Statement MCQs:** [[map2-redo-2022-11-14#IV.2|2022 re-do IV.2]] (crossover); [[map2-2023-10-25#III.2|October 2023 III.2]] (constructive, section 1); [[map2-redo-2023-11-06#III.1|November 2023 re-do III.1]] (nearest neighbour) and [[map2-redo-2023-11-06#III.3|III.3]] (intensification, section 5); [[map2-redo-2024-11-06#III.4|2024 re-do III.4]] (metaheuristics vs exact); [[final-2021-11-25#V.1|2021 exam V.1–V.2]] (simulated annealing and tabu search, Gray code); [[final-2022-02-23#V.1|February 2022 V.1–V.2]] (genetic algorithms, Gray code) [EXAMS p191, p235, p250, p251–255, p276].
- **Exercises 17–23 (no official solutions):** greedy and improved greedy, swap neighbours, nearest-neighbour tours on two matrices, $V^2$ local search, a perturbation, knapsack crossover, OX crossover [EXR p9–10]. Exercises 17–18 for instance (a) are [[l16-heuristics-and-metaheuristics#Putting it together]].
- **Older essays with official answers or outlines:** the 2012 genetic algorithm (section 8), simulated annealing for a knapsack (2013), simulated annealing and tabu search for a knapsack (2014) or a spanning tree with side constraints (2014–2015, pointer-only or no answer), Gray code (2015, section 9) [EXAMS p16, p46, p58, p72, p88, p100].

## Slide map

| Section | Slides (PDF pages) |
|---|---|
| 1. Why heuristics | LS p4–5 · W1314 p5, p11, p25 |
| 2. Constructive heuristics | LS p7–10 · W1314 p11 |
| 3. Neighbourhoods | LS p12, p14, p22 · W1314 p13 |
| 4. Local search and local optima | LS p13, p15–16, p22–23 |
| 5. Metaheuristics | LS p17–20 · W1314 p6–7, p12, p23, p26 |
| 6. Simulated annealing | W1314 p7, p14, p33–39 |
| 7. Tabu search | W1314 p13, p15, p26 · LS p18 |
| 8. Genetic algorithms | W1314 p16–18, p21–22 |
| 9. Gray code | W1314 p19–20 |
| Skipped (see What to skip) | W1314 p1–4, p8–10, p24, p27–32, p40–45 · LS p1–3, p6, p11, p17, p21 |
