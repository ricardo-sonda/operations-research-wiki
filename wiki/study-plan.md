---
title: "Study plan"
type: hub
tags: [plan]
updated: 2026-12-06
---

> [!abstract] The facts
> - **Grade:** group project 50% (minimum 7.5) + the two MAPs 50% (their average at least 7.5); overall average at least 9.5 [W12 p19].
> - **Your route:** the project, plus the **MAP re-dos on Wednesday 27 January 2027, time TBA** [PLAN p3]. The plan gives one date for both re-dos, and in each year from 2022 to 2025 the two re-dos were sat on the same day [EXAMS p224, p230], [EXAMS p289, p295]. Whether they run back to back is **unknown**.
> - **Project:** report due Friday 18 December 2026, 23:59; presentations Monday 4 and Tuesday 5 January 2027 [PLAN p3].
> - **Format:** each MAP is 30 minutes and 20 points, mostly multiple choice with deductions for wrong answers [EXAMS p283–284]. See [[exam-patterns|Exam patterns]].
> - **Unknown:** the re-do time, and whether a re-do replaces a grade from the regular sitting (MAP 1 on 2 November, MAP 2 on 17 December 2026 [PLAN p2–3]). Ask the lecturers; see [[gaps|Gaps and errors]].

## What score do I need? (Claude)

The final grade is half the project plus half the MAP average, with three minimums: project at least 7.5, MAP average at least 7.5, overall at least 9.5 [W12 p19]. Rounding rules aren't stated. So the MAP average you need is the larger of 7.5 and $19 - \text{project}$:

| Project grade | MAP average needed | Check |
|---|---|---|
| 11.5 or more | 7.5 | the MAP minimum is what binds |
| 11 | 8 | $0.5 \times 11 + 0.5 \times 8 = 9.5$ |
| 10 | 9 | $0.5 \times 10 + 0.5 \times 9 = 9.5$ |
| 9 | 10 | $0.5 \times 9 + 0.5 \times 10 = 9.5$ |
| below 7.5 | can't pass | the project minimum fails |

**Example.** With a project grade of 14, MAP 1 = 9 and MAP 2 = 6 pass: only the *average* has a minimum, and it's exactly 7.5. The overall grade is $0.5 \times 14 + 0.5 \times 7.5 = 10.75$.

**What 7.5 looks like on a paper.** On a typical MAP 2: the shortest-path label (2.5) + the bounded flow (2) + the neighbour list (2) + one multi-objective item (2) = 8.5. On a typical MAP 1: the modelling story (3–4.5) + the knapsack graph (2) + both branch-and-bound parts (4) = 9–10.5. Aim for about 10 per paper so that a few wrong ticks don't sink you.

## Triage

Tiers and full hours come from each chapter's own page; three tiers are lowered here (marked) because the exam map shows the material retired since 2022. "Core" is the shortest route that covers the MAP patterns; the hours for it are Claude's estimates, for learning and practising to MAP standard. Section numbers refer to the chapter.

| Chapter | MAP | Tier | Full h | Core sections | Core h | Patterns | Why |
|---|---|---|---|---|---|---|---|
| [[l01-how-or-works\|1 · How OR works]] | none | must | 1 | §2, §5 | 0.25 | P1 | The grading rules (repeated above) and one past question on the decision process |
| [[l02-lp-models-and-graphical-method\|2 · LP models, graphical method]] | 1 | must | 3 | §1, §5–8 | 1.5 | P7 | The LP optimum from a drawing (7 papers), and the base of P8–P9. §9 (CPLEX) is for the project |
| [[l03-simplex-method\|3 · Simplex: why]] | 1 | **nice** (lowered) | 1.5 | §3 | 0.25 | P5 | The simplex was only ever worked inside the retired Gomory and bi-objective-simplex questions. The MAPs asked two statements: when to use it (2022) and how to start it (2025 re-do) |
| [[l04-simplex-tableau\|4 · Tableau]] | 1 | **nice** (lowered) | 2.5 | none | 0 | P5 | Tableau pivoting served only the retired questions (R1, R4). One MAP item read dual values off a tableau (2024 re-do): full route |
| [[l05-duality\|5 · Duality]] | 1 | must | 2.5 | §1, §3–5 | 1.5 | P5 | One statement question in every MAP 1 |
| [[l06-dual-simplex-and-reoptimisation\|6 · Dual simplex]] | 1 | **nice** (lowered) | 2.5 | §2 | 0.5 | P5 | Re-optimising belongs to the retired Gomory question (R1). The MAPs ask only when the dual simplex is used (2 papers) |
| [[l07-building-milp-models\|7 · MILP models]] | 1 | must | 3 | §1–8 | 2.5 | P1, P3 | The biggest MAP 1 pattern, 3–8.5 points in every paper; also the project's modelling |
| [[l08-modelling-tricks\|8 · Modelling tricks]] | 1 | must | 3 | §1–6 | 2.5 | P2, P3, P4 | Two to four logic items in every MAP 1 |
| [[l09-knapsack-and-dynamic-programming\|9 · Knapsack DP]] | 1 | must | 2.5 | §2–4 | 1.5 | P6 | 2–2.5 points in every MAP 1, fully mechanical |
| [[l10-branch-and-bound\|10 · Branch-and-bound]] | 1 | must | 3 | §1, §3–5, §7 | 2 | P8 | 2.5–4 points in seven of eight MAP 1s |
| [[l11-cutting-planes-and-preprocessing\|11 · Cuts]] | 1 | must | 2.5 | §1–2, §6 | 1.25 | P9 | 2.5–5 points in seven MAPs. §3–5 and §7 are retired (R1, R2) |
| [[l12-network-flows\|12 · Network flows]] | 2 | must | 3 | §1, §3–4 | 1.25 | P12 | A bounded-flow question in every MAP 2. The network simplex (§5–6) is retired (R3) |
| [[l13-shortest-paths-and-max-flow\|13 · Shortest path, max flow]] | 2 | must | 2.5 | §1–5 | 1.5 | P10, P11 | Shortest path in every MAP 2, max flow in five. You know the algorithms from TDT4120 |
| [[l14-transportation-assignment-mst\|14 · Assignment, MST]] | 2 | must | 2.5 | §3, §5 | 1.25 | P13 | Assignment or spanning tree in six of eight MAP 2s. Full transportation and negative-cycle runs are retired (R3) |
| [[l15-multi-objective-optimisation\|15 · Multi-objective]] | 2 | must | 3 | §1–3, §6–10 | 2.5 | P14, P15, P16 | The biggest MAP 2 block, 7.5 points in each 2025 paper. Full runs of §4–5 and §11 are retired (R4) |
| [[l16-heuristics-and-metaheuristics\|16 · Heuristics]] | 2 | must | 2.5 | §1–5 | 1.5 | P17, P18 | 4 points in each 2025 paper. §6–9 come up only as statements |
| | | | **40.5** | | **21.75** | | |

### Past papers

| Papers | How many | Hours | Route |
|---|---|---|---|
| 2024 MAP 1 and 2024 MAP 2 | 2 | 2 | core, over Christmas |
| 2025 MAP 1, MAP 2, MAP 1 re-do, MAP 2 re-do | 4 | 4 | core, as mock exams in January |
| 2024 re-dos and the eight 2022–2023 MAPs | 10 | 10 | full |
| the 2021–2022 exams and the 2012–2020 papers | 29 | — | only to drill a weak pattern |

Each MAP takes about an hour: 30 minutes timed, 30 minutes marking against the official answers (Claude). The list is on [[practice/index|Practice]].

**Core route ≈ 28 h** (21.75 h of chapters, 6 h of papers, a last reread). **Full route ≈ 57 h** (every chapter and all sixteen MAPs). **Minimum ≈ 23 h**: the core route after the cuts in the box at the end.

## Calendar

*Assumptions (Claude):* until the Christmas break you study at weekends only, and the break gives about eight study days. With five courses that's roughly 18 study days of about 6 hours, so 110 hours for everything. This plan gives the MAPs about 28 of them, a quarter, because this course has two papers and the last exam; the project's own hours (report and presentation) come on top. The break's dates are **unknown**; the plan assumes roughly 23 December to 3 January and leaves the rest of the break to other courses.

| When | What | Hours |
|---|---|---|
| Sat 12 – Sun 13 Dec | Project report weekend. For the MAPs, only [[l07-building-milp-models\|Chapter 7]] §1–8 (P1), which is also the project's modelling | 2.5 |
| **Fri 18 Dec, 23:59** | **Project report due** [PLAN p3] | — |
| Sat 19 – Sun 20 Dec | [[l08-modelling-tricks\|Chapter 8]] §1–6 (P2–P4); [[l02-lp-models-and-graphical-method\|Chapter 2]] §1, §5–8 (P7) | 4 |
| Christmas, day 1 | [[l09-knapsack-and-dynamic-programming\|Chapter 9]] §2–4 (P6); [[l10-branch-and-bound\|Chapter 10]] §1, §3–5, §7 (P8); [[l11-cutting-planes-and-preprocessing\|Chapter 11]] §1–2, §6 (P9) | 4.75 |
| Christmas, day 2 | [[l05-duality\|Chapter 5]] §1, §3–5, [[l06-dual-simplex-and-reoptimisation\|Chapter 6]] §2 and [[l03-simplex-method\|Chapter 3]] §3 (P5); [[l01-how-or-works\|Chapter 1]] §2 → **timed: 2024 MAP 1**, then mark it | 3.5 |
| Christmas, day 3 | [[l12-network-flows\|Chapter 12]] §1, §3–4 (P12); [[l13-shortest-paths-and-max-flow\|Chapter 13]] (P10, P11); [[l14-transportation-assignment-mst\|Chapter 14]] §3, §5 (P13) | 4 |
| Christmas, day 4 | [[l15-multi-objective-optimisation\|Chapter 15]] §1–3, §6–10 (P14–P16); [[l16-heuristics-and-metaheuristics\|Chapter 16]] §1–5 (P17, P18) → **timed: 2024 MAP 2**, then mark it | 5 |
| **Mon 4 – Tue 5 Jan** | **Project presentations** [PLAN p3]. Your group's slot is unknown | — |
| Sat 9 – Sun 10 Jan | Other courses. Full route only: 2023 MAP 1 and MAP 2, timed | (2) |
| Sat 16 – Sun 17 Jan | **Mock 1:** 2025 MAP 1 and 2025 MAP 2, back to back, timed; mark them pattern by pattern | 2 |
| Sat 23 – Sun 24 Jan | Mostly another course, whose exam is on Mon 25 Jan. Reread every Traps list in [[exam-patterns|Exam patterns]] | 0.5 |
| Tue 26 Jan, if free | **Mock 2:** the 2025 MAP 1 and MAP 2 re-dos, back to back, then marked. If Tuesday isn't free, move this to Sun 24 Jan | 2 |
| **Wed 27 Jan** | **MAP re-dos**, time TBA [PLAN p3] | — |
| | **Total (core route)** | **≈ 28** |

MAP 1 material is finished before the first MAP 1 paper (Christmas day 2), MAP 2 material before the first MAP 2 paper (day 4), and the four 2025 papers come last, closest in form to your re-dos.

> [!tip] If you fall behind (Claude)
> Drop in this order: the 2023 papers (full route anyway) → P5, LP theory (Chapter 5 and the bits of Chapters 3 and 6: one 2-point question per MAP 1, and the most new material for you) → P13, assignment and spanning trees (Chapter 14) → P16, bi-objective labels (Chapter 15 §10) → P18, heuristic statements (Chapter 16 §1–2, §5).
> **Never drop** P1, P2, P6 and P8 (Chapters 7, 8, 9 and 10) or P10, P12, P15 and P17 (Chapters 12, 13, 15 and 16). On an average 2022–2025 paper they're worth about 14 of MAP 1's 20 points and 9 of MAP 2's: a pass with room for mistakes.

## Before 27 January

- Ask the lecturers (or check the course page) for the re-do time and room, and confirm that you can sit both re-dos that day (Claude).
- Bring pencils, a rubber, pens that aren't red, a ruler and a basic scientific calculator; no graphing or memory calculators, no phones or watches [EXAMS p283].
