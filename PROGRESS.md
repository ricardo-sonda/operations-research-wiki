# PROGRESS: Intermediate Operations Research (CIO) wiki

Status board for resuming across sessions. Update it at every checkpoint and commit.

## Done
- Repo scaffold from the game-theory pilot: `tools/` (extract, highlights, check_links, figures) plus the new `tools/readability.py`, Quartz `site/` (v4.5.2, compact tables for tableaus), deploy workflow, `.gitignore` (raw/ private). Course files moved into `raw/` (admin, lectures, exercises, exams, solutions, project).
- All PDFs extracted to `raw/_extracted/`. All lecture decks read (text). Exam compilation structure partly mapped (see `wiki/meta/sources.md`).
- `WRITING-BRIEF.md`: diagnosis of why the game-theory lecture pages read dense, plus the new writing rules and writer prompt. Approved by Ricardo 2026-11-29 and built into `CLAUDE.md` §3, §4, §7, §9.
- Sample in the new style: Chapter 3 `l03-simplex-method.md` (why the simplex method works, in dictionary form) and Chapter 4 `l04-simplex-tableau.md` (the tableau, reading it, special cases, minimisation, multiple-choice practice, Exercise 6). The original single l03 was split per WRITING-BRIEF §C4 after the verifier fixes pushed it past 400 lines; later chapter numbers shift by one (16 chapters). Two redrawn figures (`lp-corners.svg`, `simplex-path.svg`). Two rounds of reader and fact verifiers; all findings applied; every number re-checked with exact fractions. Hub pages: `index.md`, `lectures/index.md`, `meta/sources.md`, `meta/gaps.md`.

## In progress
- Ricardo reviews the sample chapters 3–4 (tone, depth, length).
- Open question for Ricardo: Chapter 4 is 447 lines (prose 3,670 words, inside the 2,500–4,500 target) because tableaus take many lines. Proposal: cap length by prose words (`tools/readability.py` reports them), not lines.

## Next
1. Apply Ricardo's feedback on chapters 3–4, then write the other 14 chapters in order (plan in `WRITING-BRIEF.md` §B2 and `wiki/lectures/index.md`), each followed by a reader verifier and a fact verifier.
2. Map the scanned exam pages (EXAMS p59–72, p89–282): find each paper's date and kind, and read the ticked MCQ answers. Then write the past-paper pages, `exam-patterns.md` and `study-plan.md`.
3. Topic cards (revision layer) once the chapters exist.
4. Project section (`wiki/project/`): rules, timeline, MILP modelling guide.
5. Ask Ricardo before creating the GitHub repo `operations-research-wiki` and pushing (outward-facing).

## Decisions (from Ricardo, 2026-11-29)
- Lecture pages teach fully and gently; topic pages become short revision cards that link back.
- Lecture pages cite once per section (*Sources:* line); inline citations only for exam facts.
- One sample chapter (l03, simplex) before the rest.

## Session log
- 2026-11-29 (session 1): scaffolded the repo, extracted all sources, read all lecture decks, mapped part of the exam compilation, wrote the readability diagnosis and writing brief (approved), rewrote CLAUDE.md with the new rules, wrote the sample simplex chapters (split into l03 + l04) with figures and hub pages, added the readability lint and compact table CSS, ran two rounds of reader and fact verifiers and applied every finding.
