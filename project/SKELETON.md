# GIRA overnight rebalancing: project skeleton

**Due Friday 18 December, 23:59.** One zip on Fenix: report (PDF, plan for 15 pages), slides (PDF, max 20), solver and data files.

> Planning draft made with Claude. Check the model, rerun every number and write the text yourselves. You may get an oral exam, so all of you must be able to explain all of it.

## 1. The project in short

**Question:** GIRA is closed from 02:00 to 06:00. Which stations should one van visit, in what order, and how many bikes should it move, so the stations start the morning close to their targets?

**Approach:** a small MILP using course methods, applied to open GIRA data. We don't claim a new method. A 2019 IST thesis [1] and a 2023 paper [2] already study this problem for GIRA, so say it openly in the introduction: *we apply a simplified model to open data*.

**Differences from the thesis:** one van instead of several, targets estimated from open data, and targets may be missed at a cost.

## 2. Problem description

GIRA is Lisbon's dock-based bike-sharing system. Riders take a bike at one station and return it at another, so the network drifts out of balance. On weekday mornings (06–10), commuting is the clearest pattern: Entrecampos, a train hub, loses about 26 bikes, while Marquês de Pombal gains about 17. An empty station has no bikes to rent, and a full one has no free dock for returns.

GIRA is closed from 02:00 to 06:00, so the number of bikes at each station only changes when the operator moves them. This makes the problem *static*. During these four hours, one van leaves the depot empty, picks up bikes at stations with too many, drops them off at stations with too few, and returns empty.

**Given** the bikes at each station at 02:00, its docks and its morning target, **decide**:
1. which stations the van visits, and in what order
2. how many bikes it picks up or drops off at each stop

**The goal** is to get as close to the targets as possible, with a small weight on distance driven. The plan must respect the van's capacity, the docks at each station and the length of the shift.

The two decisions depend on each other: the van can only drop off bikes it has already picked up, so the order of the route limits the quantities.

**Simplification:** the real operator has several vans and does most of its rebalancing after the morning peak [1]. We plan one van, at night only.

## 3. Report outline (15 pages)

| Section | Pages | What goes in it |
|---|---|---|
| Cover, integrity declaration | 2 | Names, contacts, signatures |
| 1. Introduction | 1 | GIRA, the question, credit to [1, 2] |
| 2. Literature review | 1 | Exact targets [1, 4], penalties for missing them [3], survey [6] |
| 3. Problem definition | 1.5 | Inputs, decisions, assumptions, a 4-station example with a drawing |
| 4. MILP model | 2.5 | Symbols, objective, one sentence per constraint |
| 5. Software | 0.5 | CPLEX/OPL setup |
| 6. Data | 2 | Cleaning, targets, distances, map |
| 7. Results and sensitivity | 3 | Section 6 below |
| 8. Conclusions, references | 1.5 | Advice to the operator, limits |

## 4. Draft model

**Assumptions:** one van that starts and ends empty at the depot, at most one visit per station, one type of bike, no demand during the shift.

**Data:** $n$ stations in set $N$, depot $0$. Station $i$ has $b_i$ bikes at 02:00, $c_i$ docks and target $g_i$. Distance $d_{ij}$ (km), driving time $t_{ij}$ (min), time per stop $\sigma$, van capacity $Q$, shift length $T$, weight per km $w$.

**Decisions**
- $x_{ij} \in \{0,1\}$: the van drives from $i$ to $j$
- $p_i, r_i \ge 0$, integer: bikes picked up and dropped off at $i$
- $y_{ij} \ge 0$: bikes on board between $i$ and $j$
- $m_i, e_i \ge 0$: bikes missing and bikes too many at $i$ in the morning
- $1 \le u_i \le n$: position of station $i$ in the route (MTZ)

**Objective:** missed bikes plus a small weight on distance.

$$\min \sum_{i \in N} (m_i + e_i) + w \sum_{i,j} d_{ij} x_{ij}$$

| Constraint | Meaning |
|---|---|
| $\sum_j x_{0j} \le 1$ | One van |
| $\sum_j x_{ij} = \sum_j x_{ji} \le 1$ for $i \in N$ | If the van arrives, it leaves; at most one visit |
| $u_i - u_j + n x_{ij} \le n - 1$ for $i \ne j \in N$ | No subtours (MTZ) |
| $\sum_j y_{ij} - \sum_j y_{ji} = p_i - r_i$ for $i \in N$ | The load changes by what is picked up or dropped |
| $y_{ij} \le Q x_{ij}$, and $y_{0j} = y_{i0} = 0$ | Van capacity; start and end empty |
| $p_i \le b_i$, $r_i \le c_i - b_i$ | Can't take bikes or fill docks that aren't there |
| $p_i + r_i \le Q \sum_j x_{ij}$ | Only move bikes where the van stops |
| $b_i - p_i + r_i + m_i - e_i = g_i$ | Counts the bikes missing or too many |
| $\sum_{i,j} t_{ij} x_{ij} + \sigma \sum_{i \in N} \sum_j x_{ij} \le T$ | Driving plus stops fit in the shift |

## 5. Data plan

1. **Source:** Zenodo [7] (CC BY 4.0, cite it), the same data as `cml_gira/`. Usable from 13 Dec 2018 to 28 Feb 2019.
2. **Clean:** identify stations by the number at the start of the name, because some names change. Use weekdays only and skip holidays.
3. **Target:** $g_i = (c_i - a_i)/2$, rounded and kept between 0 and $c_i$, where $a_i$ is the station's average change in bikes from 06:00 to 10:00. This leaves the same margin against running empty and filling up. Entrecampos (40 docks, loses 26) gets 33. Marquês de Pombal (33 docks, gains 17) gets 8.
4. **Stations:** on the chosen night, take the 5 furthest below target and the 5 furthest above.
5. **Limits to admit:** the readings include the operator's own van moves, and an empty station hides riders who gave up.

| Parameter | Start value | Source |
|---|---|---|
| Shift $T$ | 240 min | Closed 02–06 [1] |
| Time per stop $\sigma$ | 15 min | The operator, via [1] |
| Speed | 30 km/h | [1], following [5] |
| Distance | straight line × 1.4 | [1], following [5] |
| Capacity $Q$ | 12 | Van (5) plus a 7-bike trailer [1] |
| Weight $w$ | 0.01 | Our choice: missed bikes come first |
| Depot | Cabo Ruivo | 2021 news report [8], assumed the same in 2019 |

## 6. Experiments

1. **Check:** a 4-station example solved by hand and in CPLEX.
2. **Base case:** one typical night, 10 stations. Show the route map and a before/after table.
3. **Sensitivity:** change one thing at a time: capacity (5, 12, 15), shift (180, 240, 300 min), weight (0.01, 1, 2).
4. **Robustness:** the same model on two other nights.
5. **Optional:** limit the km and re-solve (ε-constraint) to draw a trade-off curve.

**Feasibility test** (Claude's prototype with the HiGHS solver; not results for the report): 270 variables and about 250 constraints, so it fits the free CPLEX edition (limit 1,000 of each). Every run solved to optimality in under 2 seconds. On 9 January, the van cut missed bikes from 80 to 20. Without a trailer (5 bikes) it only got to 40, and with a 3-hour shift to 30.

## 7. How this meets the assessment criteria

| Criterion | How we meet it |
|---|---|
| Relevance | Real Lisbon system and data |
| Structure | Follows the suggested outline |
| Quality and clarity | Small model, hand-checked example, one sentence per constraint |
| Solver code | Short OPL model solved to optimality |
| Autonomy | Own targets and tests; everyone can explain the model |
| References | Core papers cited, the GIRA thesis credited openly |

**What we give up:** some credit for innovation (note F4). That's a deliberate choice to stay within the syllabus.

## 8. Plan

MAP 2 is on Thursday 17 December at 10:00, so aim to finish on the 16th.

| By | Done |
|---|---|
| Mon 7 Dec | Agree on the scope, confirm the group size with the professor, split the work |
| Wed 9 Dec | Data cleaned, targets set, 4-station example solved |
| Sun 13 Dec | Experiments 1–4 done; report sections 1–6 drafted |
| Tue 15 Dec | Results, conclusions and slides drafted |
| Wed 16 Dec | Everyone proofreads and signs; zip ready |
| Fri 18 Dec | Final deadline; upload once |

**Roles:** (A) data and maps, (B) model and CPLEX, (C) literature, writing and slides.

## References

1. Rodrigues, M. G. G. C. (2019). *Planning Nightly Rebalancing in Bike Sharing Systems: GIRA case study*. MSc thesis, Instituto Superior Técnico. [PDF](https://fenix.tecnico.ulisboa.pt/downloadFile/1407770020547053/Dissertacao%20final%20-%20Miguel%20Chastre%20Rodrigues%20-%20vF%20-%20n78172.pdf)
2. Chastre, M. R., & Andrade, A. R. (2023). Rebalancing in bike sharing systems: Application to the Lisbon case study. *Case Studies on Transport Policy*, 13, 101071. [doi](https://doi.org/10.1016/j.cstp.2023.101071) (full text not read yet: get it through IST and check how it differs from our model)
3. Raviv, T., Tzur, M., & Forma, I. A. (2013). Static repositioning in a bike-sharing system: models and solution approaches. *EURO Journal on Transportation and Logistics*. [doi](https://doi.org/10.1007/s13676-012-0017-6)
4. Dell'Amico, M., Hadjicostantinou, E., Iori, M., & Novellani, S. (2014). The bike sharing rebalancing problem: Mathematical formulations and benchmark instances. *Omega*, 45, 7–19. [doi](https://doi.org/10.1016/j.omega.2013.12.001)
5. Schuijbroek, J., Hampshire, R. C., & van Hoeve, W.-J. (2017). Inventory rebalancing and vehicle routing in bike sharing systems. *European Journal of Operational Research*, 257(3), 992–1004. [doi](https://doi.org/10.1016/j.ejor.2016.08.029)
6. Espegren, H. M., Kristianslund, J., Andersson, H., & Fagerholt, K. (2016). The static bicycle repositioning problem: Literature survey and new formulation. *Computational Logistics (ICCL 2016)*. [Link](https://link.springer.com/chapter/10.1007/978-3-319-44896-1_22)
7. EMEL. *GIRA bike-sharing docking station data*. Zenodo. [doi](https://doi.org/10.5281/zenodo.19074141)
8. Mensagem de Lisboa (26 March 2021). [Article on GIRA's workshop and control room](https://amensagem.pt/2021/03/26/bicicletas-gira-lisboa-emel-partilhadas-localizacao-oficina-comando-central/)
