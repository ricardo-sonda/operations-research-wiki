# PROGRESS: Intermediate Operations Research (CIO) wiki

Status board for resuming across sessions. Update it at every checkpoint and commit.

## Done
- Repo scaffold from the game-theory pilot: `tools/` (extract, highlights, check_links, figures) plus the new `tools/readability.py`, Quartz `site/` (v4.5.2, compact tables for tableaus), deploy workflow, `.gitignore` (raw/ private). Course files moved into `raw/` (admin, lectures, exercises, exams, solutions, project).
- All PDFs extracted to `raw/_extracted/`. All lecture decks read (text). Exam compilation structure partly mapped (see `wiki/meta/sources.md`).
- `WRITING-BRIEF.md`: diagnosis of why the game-theory lecture pages read dense, plus the new writing rules and writer prompt. Approved by Ricardo 2026-11-29 and built into `CLAUDE.md` §3, §4, §7, §9.
- Sample in the new style: Chapter 3 `l03-simplex-method.md` (why the simplex method works, in dictionary form) and Chapter 4 `l04-simplex-tableau.md` (the tableau, reading it, special cases, minimisation, multiple-choice practice, Exercise 6). The original single l03 was split per WRITING-BRIEF §C4 after the verifier fixes pushed it past 400 lines; later chapter numbers shift by one (16 chapters). Two redrawn figures (`lp-corners.svg`, `simplex-path.svg`). Two rounds of reader and fact verifiers; all findings applied; every number re-checked with exact fractions. Hub pages: `index.md`, `lectures/index.md`, `meta/sources.md`, `meta/gaps.md`.

## In progress
- Writing chapters one at a time (Ricardo, 2026-12-05: one lecture at a time; stop before the 5-hour usage limit and resume after the reset). Each chapter: one writer agent following `notes/chapter-plan.md` (§A rules + §B spec), self-checked, no separate verifiers; then link it in `wiki/lectures/index.md`, add its gaps to `wiki/meta/gaps.md`, commit.
- **All 16 chapters are written** (2026-12-06). **Practice layer in progress** (spec: `notes/chapter-plan.md` §D): `exam-patterns.md` (P1–P18, retired R1–R5), `study-plan.md`, `practice/index.md` and past-paper pages for all 16 MAPs (2022–2025) and the 2021 and 2022 exams are written. **Next:** waiting for Ricardo to choose how to cover the 27 open-question papers of 2012–2020 (full pages or a compact index). Then topic cards and the project section.
- Writer briefs: give the writer the current session's scratchpad path (the one in `notes/chapter-plan.md` §A2 is stale) and tell it which earlier chapters it builds on.

## Next
1. ~~Chapters 1–16~~ done.
2. Past-paper pages (`wiki/practice/exams/`): in progress, see above. `exam-patterns.md` and `study-plan.md` done.
3. Topic cards (revision layer) once the chapters exist.
4. Project section (`wiki/project/`): rules, timeline, MILP modelling guide. The group's own files go in `project/` (top level, committed 2026-12-06 at Ricardo's request to share with his group; public like the rest of the repo). It holds the starting material from `raw/project/` plus `SKELETON.md` (2026-12-06): question, draft MILP, data plan, experiments, report outline and schedule.
5. ~~GitHub repo~~: exists and is public (`ricardo-sonda/operations-research-wiki`, site https://ricardo-sonda.github.io/operations-research-wiki/). Ricardo asked to push on 2026-12-06.

## Decisions (from Ricardo, 2026-11-29)
- Lecture pages teach fully and gently; topic pages become short revision cards that link back.
- Lecture pages cite once per section (*Sources:* line); inline citations only for exam facts.
- One sample chapter (l03, simplex) before the rest.

## Findings to remember
- **The 2025 papers have answer keys** (found 2026-12-05): the official letters are handwritten in the answer table on each cover (EXAMS p283, p289, p295), and the MAP 1 re-do has short written answers on p290–291. The handwriting is vector drawing, so text extraction misses it: always look at the page image. Filled into `notes/exam-map.md` §2 (papers 43–45).
- **Folded callouts were leaking answers** (fixed 2026-12-05): Quartz 4.5.2 collapses only the first block of a folded callout, so answers after the *Source:* line showed while folded. `site/custom.scss` now hides the whole body. The published game-theory site uses the same Quartz version and has no such fix: it probably leaks too (not fixed there yet).
- **Mermaid in headless Chrome:** on long pages (Chapters 1, 7, 10) only the first diagrams render in headless screenshots; each renders alone. Probably a headless artefact; not yet checked in a real browser.

## Session log
- 2026-11-29 (session 1): scaffolded the repo, extracted all sources, read all lecture decks, mapped part of the exam compilation, wrote the readability diagnosis and writing brief (approved), rewrote CLAUDE.md with the new rules, wrote the sample simplex chapters (split into l03 + l04) with figures and hub pages, added the readability lint and compact table CSS, ran two rounds of reader and fact verifiers and applied every finding.
- 2026-12-05 (session 2): after the usage limit cut the parallel batch, switched to one chapter at a time. Finished and committed chapters 1, 2, 5 (drafts from the cut batch, finished by agents) and wrote chapter 6. Exam map of all 45 papers in `notes/exam-map.md`. Stopped at 75% of the 5-hour window; timer set to resume with chapter 7 after the reset.
- 2026-12-05 (session 3): wrote chapters 7 (MILP models, 4,999 words) and 8 (modelling tricks, 5,141 words) with one writer agent each; linked them, logged seven new source slips in `gaps.md`. Found the handwritten 2025 answer keys; relabelled the Chapter 2 and 4 answers as official (they agreed) and fixed the exam map, `sources.md` and `gaps.md`. Then chapters 9 (knapsack and DP, 4,120 words) and 10 (branch-and-bound, 5,086 words), with their links and slips; fixed the folded-callout leak site-wide. Stopped after chapter 10 at Ricardo's request, at about 25% of the 5-hour window.
- 2026-12-05 (session 3, evening): wrote chapters 11–14 one at a time (each ~13–20% of the 5-hour window), linked them, logged their slips in gaps.md. Stopped at 82%; timer set for 01:27 to resume with chapter 15.
- 2026-12-06 (session 3, night, after the timer): wrote chapters 15 (multi-objective, 4,390 words) and 16 (heuristics, 4,431 words), about 19% of the 5-hour window each; linked them and logged their slips (achievement-function ρ sign, 2013 simulated-annealing answer, the $V^3$ size formula). Checked the 2021 exam's Versions A and C: they negate some statements, so their letter keys differ legitimately; noted in the exam map.
- 2026-12-06 (session 3, day): pushed to GitHub at Ricardo's request (site deployed). Wrote the practice spec (§D), the exam patterns, study plan and practice index, and past-paper pages for the 2025 and 2024 MAPs (8 papers, two per agent). Made same-page anchor links explicit (Quartz drops `[[#...]]` in tables). Stopped at ~76% of the 5-hour window; timer set to resume with the 2023 MAPs.
- 2026-12-06 (session 3, afternoon, after the timer): past-paper pages for the 2023 and 2022 MAPs and the 2021 and 2022 exams (10 papers, one pair per agent, ~12–15% of the 5-hour window each); pushed after each. Exam-map fixes: 2022 MAP 2 re-do III.2 answer is 3³ not 3¹; all four handwritten neighbour lists checked and correct; 2021 versions reword options, so their keys differ (contradiction in II.4 logged in gaps.md). Stopped at ~71% to ask Ricardo about the 2012–2020 papers.
- 2026-12-06 (project session): first full draft of the group project. In `project/`: `prepare_data.py`, `gira.mod` (OPL, **not yet run in CPLEX**), `solve.py` (same model in HiGHS), `experiments.py`, `check_dp.py` (exact dynamic-programming check), `example4.dat`, `gira_2019-01-09.dat`, `results/`. Base night: 82 → 20 missed bikes, 41.6 km, 218 min; 26 weeknights solved. One change from SKELETON §4: `p_i ≤ max(b_i − g_i, 0)`, `r_i ≤ max(g_i − b_i, 0)` replace the bikes/docks limits (stops pointless swaps, same optimum). Report draft is a private Claude doc: https://claude.ai/artifact/91BdJdLGcUzopXDJEN4b6g. Open: CPLEX run, reading refs 2–6, depot point, cover and declaration, slides.
