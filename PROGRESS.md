# PROGRESS: Intermediate Operations Research (CIO) wiki

Status board for resuming across sessions. Update it at every checkpoint and commit.

## Done
- Repo scaffold from the game-theory pilot: `tools/` (extract, highlights, check_links, figures) plus the new `tools/readability.py`, Quartz `site/` (v4.5.2, compact tables for tableaus), deploy workflow, `.gitignore` (raw/ private). Course files moved into `raw/` (admin, lectures, exercises, exams, solutions, project).
- All PDFs extracted to `raw/_extracted/`. All lecture decks read (text). Exam compilation structure partly mapped (see `wiki/meta/sources.md`).
- `WRITING-BRIEF.md`: diagnosis of why the game-theory lecture pages read dense, plus the new writing rules and writer prompt. Approved by Ricardo 2026-11-29 and built into `CLAUDE.md` §3, §4, §7, §9.
- Sample chapter `wiki/lectures/l03-simplex-method.md` in the new style, with two redrawn figures (`lp-corners.svg`, `simplex-path.svg`). Every tableau checked with an exact-fraction script. Hub pages: `index.md`, `lectures/index.md`, `meta/sources.md`, `meta/gaps.md`.

## In progress
- Ricardo reviews the sample chapter l03 (tone, depth, length).

## Next
1. Apply Ricardo's feedback on l03, then write the other 14 chapters in order (plan in `WRITING-BRIEF.md` §B2 and `wiki/lectures/index.md`), each followed by a reader verifier and a fact verifier.
2. Map the scanned exam pages (EXAMS p59–72, p89–282): find each paper's date and kind, and read the ticked MCQ answers. Then write the past-paper pages, `exam-patterns.md` and `study-plan.md`.
3. Topic cards (revision layer) once the chapters exist.
4. Project section (`wiki/project/`): rules, timeline, MILP modelling guide.
5. Ask Ricardo before creating the GitHub repo `operations-research-wiki` and pushing (outward-facing).

## Decisions (from Ricardo, 2026-11-29)
- Lecture pages teach fully and gently; topic pages become short revision cards that link back.
- Lecture pages cite once per section (*Sources:* line); inline citations only for exam facts.
- One sample chapter (l03, simplex) before the rest.

## Session log
- 2026-11-29 (session 1): scaffolded the repo, extracted all sources, read all lecture decks, mapped part of the exam compilation, wrote the readability diagnosis and writing brief (approved), rewrote CLAUDE.md with the new rules, wrote sample chapter l03 with figures and hub pages, added the readability lint and compact table CSS, ran reader and fact verifiers.
