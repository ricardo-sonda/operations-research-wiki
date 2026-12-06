# Chapter plan and writer instructions (not published)

The orchestrating session gives each writer agent one chapter from §B, plus the common instructions in §A. Approved by Ricardo 2026-11-29: the style of the sample chapters 3–4. To save usage, there are no separate verifier agents: writers run the checklist in §A5 themselves.

## A. Common instructions for every writer agent

### A1. Read first
1. `CLAUDE.md` (repo rules) and `WRITING-BRIEF.md` §C (the writer prompt). Follow them exactly.
2. `wiki/lectures/l03-simplex-method.md` and `wiki/lectures/l04-simplex-tableau.md` in full. They are the approved style: match their voice, pace, structure, callouts, "What just happened", folded "Check yourself" questions, "How the MAP asks this" lines, *Sources:* lines, Words to know, What to skip, Practice and Slide map.
3. `wiki/meta/sources.md` (citation keys) and `notes/exam-map.md` if it exists (which past questions test what).

### A2. Sources
- Read every source page listed for your chapter from `raw/_extracted/<dir>/<file>.txt` (`=== pN` markers = PDF page N, which is what citations use). Read text with `cat`/`sed`, not the Read tool, for long files.
- Look at figures: `cd` to the repo, then `../.venv/bin/python -I tools/extract.py --pick raw/<dir>/<file>.pdf N1 N2 ...` renders chosen pages on one sheet (print path → read the PNG). Scanned notes and exams must be read visually. Exam pages 137–282 are stored rotated: render them with `--page`, not the contact sheets. `notes/exam-map.md` lists every paper and question.
- Python: `/Users/ricar/Desktop/school/.venv/bin/python -I`. Scratch work only in `/private/tmp/claude-501/-Users-ricar--claude-spares-spare-DGBVTG/4de0d316-e9e7-4168-8268-9800d75ecf61/scratchpad/<your-chapter>/`.

### A3. What to write
- One file: `wiki/lectures/<filename>.md` (names in §A6), title `"Chapter N · <title>"`, frontmatter as CLAUDE.md §6 (`type: lecture`, `chapter`, `sources`, `map`, `tier`, `hours`, `topics: []`, `tags`, `updated: <today>`).
- Length: as much as the teaching needs, typically 2,500–4,500 prose words (`tools/readability.py` reports them). If your chapter needs clearly more than ~5,000, stop and say so in your report with a proposed split instead of writing a monster page.
- Figures: redraw only (the slides forbid copying). Prefer Mermaid (trees, networks), Markdown tables, LaTeX. For plots, write your own script `tools/figures/<filename>.py` modelled on `tools/figures/make_figures.py` (same colours and style; output to `wiki/assets/<name>.svg`; run it). Never edit `make_figures.py` or another chapter's script.
- Worked examples: prefer the slides' or a past paper's numbers; otherwise a labelled "Claude's example". Show every step.
- Past papers: paraphrase questions, keep all numbers, never copy wording. Answers: official if present (typed answers, yellow highlights via `tools/highlights.py`, handwritten solutions, ticked boxes), otherwise a labelled Claude-written answer.

### A4. What not to touch
- Edit **only** your chapter file and your own figure script/SVGs. Don't edit `wiki/index.md`, `wiki/lectures/index.md`, `wiki/meta/*`, other chapters, `CLAUDE.md`, `PROGRESS.md` or `notes/`. Report anything those need.
- Link only to pages that exist (`ls wiki/lectures wiki/meta`). Name planned chapters in plain text ("Chapter 10"), never as a link.
- No git commands.

### A5. Self-check before you report (replaces the verifier agents)
1. **Numbers:** recompute every number on the page with an exact-fraction script (tableaus, labels, flows, trees, DP tables, objective values). Fix mismatches.
2. **Sources:** for each section, reopen the cited pages and confirm they say what the section claims. Any claim about "how often" or "which papers" must be checked against the papers. Anything from your own knowledge is labelled (Claude).
3. **Reader pass:** reread the page as Ricardo (CLAUDE.md §0: no LP/OR background, knows algorithms from TDT4120). Per section, find the first place he'd get lost (undefined term, skipped step, missing "why", symbol without words, wall of text) and fix it.
4. **Tools:** `python3 tools/readability.py wiki/lectures/<filename>.md` must report 0 problems. `python3 tools/check_links.py` must report nothing for your page except "orphan" (the orchestrator links it). Then `bash site/build.sh` must build without errors; fix any KaTeX warning from your page (e.g. no `€` inside `$...$`).

### A6. Chapters and file names (use these numbers in cross-references)
| # | File | Title |
|---|---|---|
| 1 | l01-how-or-works | How OR works and how this course is graded |
| 2 | l02-lp-models-and-graphical-method | Linear programming models and the graphical method |
| 3 | l03-simplex-method | The simplex method: why it works (written) |
| 4 | l04-simplex-tableau | The simplex tableau (written) |
| 5 | l05-duality | Duality and shadow prices |
| 6 | l06-dual-simplex-and-reoptimisation | Re-optimising: new constraints and the dual simplex |
| 7 | l07-building-milp-models | Building a MILP model |
| 8 | l08-modelling-tricks | Modelling tricks: logic, big-M and linearisation |
| 9 | l09-knapsack-and-dynamic-programming | The knapsack problem by enumeration and dynamic programming |
| 10 | l10-branch-and-bound | Branch-and-bound |
| 11 | l11-cutting-planes-and-preprocessing | Cutting planes, branch-and-cut and preprocessing |
| 12 | l12-network-flows | Network flows and the network simplex |
| 13 | l13-shortest-paths-and-max-flow | Shortest paths and maximum flow |
| 14 | l14-transportation-assignment-mst | Transportation, assignment and spanning trees |
| 15 | l15-multi-objective-optimisation | Multi-objective optimisation |
| 16 | l16-heuristics-and-metaheuristics | Heuristics and metaheuristics |

### A7. Final report (your last message, under 300 words)
File and word count; figures made; past questions used (pages); new gaps or slips found in the sources (with page); edits other pages need (e.g. links, forward references); anything you couldn't verify.

## B. Chapter specifications

Key: deck keys as in `wiki/meta/sources.md`. EXAMS pages listed are known so far; search the exam text (`raw/_extracted/exams/All_Exams_2012_2026.txt`) and `notes/exam-map.md` for more.

**Ch 1 · l01-how-or-works** (short: 1,500–2,500 words; tier must for the grading part; MAP none). What OR is and the decision-making process; the parts of a model (decision variables, constraints, objectives); the taxonomy of standard problem types; how the course runs: calendar, grading (project 50% min 7.5, MAPs 50% average min 7.5, overall ≥ 9.5), MAP format, re-dos on 27 Jan 2027, allowed material; how to use this wiki (chapters → practice). Keep the OR history/careers slides in "What to skip". Sources: W12 p4–49, W34 p3–16, PLAN p1–3, PROJ p1–2 (only the deadlines; the project gets its own section later), EXAMS p283–284 (2025 MAP format).

**Ch 2 · l02-lp-models-and-graphical-method** (MAP 1). Full treatment of what Chapter 3 §1–2 only recaps: turning a word problem into an LP (sets, indices, parameters, variables, constraints, objective: W34 p17–21; Wyndor W12 p50–51; EERT-GIF LPR p26–27); the LP assumptions (proportionality, additivity, divisibility, certainty: W12 p53); forms and transformations (≥ to ≤, equality to two inequalities, free variables, min ↔ max, matrix notation: LPR p6–13, W12 p58); the graphical method step by step (drawing a constraint's half-plane, the feasible region, naive corner enumeration, the gradient/iso-profit method: LPR p13, p24–34, W12 p59–64); reading infeasible, unbounded and multiple-optima cases from a picture; writing an LP for CPLEX in .lp format (W12 p54–55, useful for the project). Practice: EXR R1 a–e graphically (official handwritten solutions LPSOL p1–15 cover the primal optima); past graphical questions EXAMS p292 (2025 MAP 1 re-do Q6a, as printed a max whose relaxation is unbounded; see `wiki/meta/gaps.md`), and the graphical branch-and-bound questions EXAMS p3, p34 (only the LP-relaxation part belongs here). Don't duplicate Chapter 3's simplex material; link to it.

**Ch 5 · l05-duality** (MAP 1). Building the dual from an example (EERT-GIF: LPR p79–82), transformation rules for any primal (LPR p83–85, W12 p69–70, p100), weak and strong duality, dual of the dual, the possible primal/dual outcomes (LPR p86–92), complementary slackness and how to use it to find the dual solution without solving the dual (LPR p91, W12 p73, p79, p101), economic interpretation: binding/scarce/abundant, shadow prices, reduced costs as price increases, the CorkMaxPro renting story (LPR p94–104, W34 p17–32), reading dual values from the optimal tableau (LPR p82; link Chapter 4 §3). Skip Farkas' lemma (LPR p89–90) and Lagrangian duality (LPR p105–108) unless the papers ask for them (check). Practice: EXR R1 a–e duals with official solutions LPSOL p1–15 (excellent worked examples: dual model + complementary slackness); search the papers for dual questions.

**Ch 6 · l06-dual-simplex-and-reoptimisation** (MAP 1). Adding a new constraint to an optimal tableau (express it in the nonbasic variables, add a row and a slack: LPR p109–112, W12 p74–75); the dual simplex method: when it applies (optimal but infeasible tableau), leaving variable (negative b̂), entering variable (ratio test on negative row entries), the pivot (LPR p113–116, W12 p76–79); continuing Chapter 4's Exercise 6 with Exercises 9–10 (W12 p101–102: add x1 + x2 ≤ 2, re-optimise); the link to branch-and-bound re-optimisation (W78 p24–27) and Gomory cuts (EXAMS p5, p36–37, p51, p76 have official worked answers: use them as the main exam examples, re-optimisation part only; the cut derivation itself is Chapter 11's — explain just enough to follow).

**Ch 7 · l07-building-milp-models** (MAP 1). The modelling recipe (activity-focused thinking: givens, operations, objective; intra/inter-activity information: W34 p3–16; sets/indices/parameters/variables notation: W34 p20); integer vs binary vs mixed programs (W78 p6–7); the standard models with their formulations: assignment, MST, TSP (with MTZ subtour constraints), SAT, knapsack, set cover, facility location, k-cluster, job sequencing, minimum unsatisfying subsystem (W12 p80–92, W56 p3–18), the CPLEX example models: knapsack, single-machine scheduling, just-in-time scheduling, lot-sizing, ATSP-MTZ (CPX p1–20); the formulation exercises: merchant of Baghdad, final exams, World Health Council, Peterson & Johnson, Sudoku, wooden planks (W12 p94–98, WOOD; handwritten solutions RES p1–10, CPXN, MILPN). Choose the 5–7 models the papers actually ask (check MAP 1 modelling questions, e.g. EXAMS p1–2, p31, p73, p290 and `notes/exam-map.md`); put the rest in a compact catalogue table. If this needs more than ~5,000 words, propose a split.

**Ch 8 · l08-modelling-tricks** (MAP 1). Linearisation and logic: min-max/max-min with an auxiliary variable, binary expansion of an integer, product of binaries (and of three binaries), ranges and either-or with big-M (how to choose M), implications, discrete value sets, fixed costs, min-min, linear-fractional objectives, piecewise-linear functions, the L1-norm, CNF statements as linear inequalities (W34 p38–92). Exams: EXAMS p291 (2025 Q2 three-binary product, Q3 a value for M), EXAMS p2 (2012 Q1.2 linearise a fractional objective) and others in the papers/map.

**Ch 9 · l09-knapsack-and-dynamic-programming** (MAP 1). The knapsack problem: enumeration tree and pruning by feasibility (W56 p19–22), dynamic programming as a longest path in a layered network with labels [predecessor, value] (W56 p23–24), the greedy heuristic as a preview (LS p7–8, full treatment Chapter 16). Practice: EXR ex 1 (three instances; solve and verify), EXAMS p291–292 (2025 MAP 1 re-do Q5: which path is optimal). Mention the bi-objective version comes in Chapter 15.

**Ch 10 · l10-branch-and-bound** (MAP 1). Relaxation and bounds; why rounding fails; explicit vs implicit enumeration; branching on a fractional variable, bounding, the three pruning rules (infeasibility, integrality, bound), node selection (best bound), the graphical solution of 2-variable problems; re-optimising subproblems with the dual simplex (link Chapter 6); the general algorithm (W78 p1–29). Practice: EXR ex 2 (knapsack B&B with the ratio-ordering relaxation tip) and ex 3; EXAMS graphical B&B p3, p34, p49–50 (2014, handwritten answers), the 2025 MAP 1 re-do Q6–Q7 (EXAMS p292–294) and others in the map.

**Ch 11 · l11-cutting-planes-and-preprocessing** (MAP 1). Valid inequalities and cuts, the convex hull, the Chvátal–Gomory procedure (combine, round LHS, round RHS), Gomory cuts from a tableau row (fractional parts), adding a cut and re-optimising with the dual simplex, branch-and-cut, preprocessing logic for 0-1 problems (W78 p32–61). Practice: EXR ex 4–6; EXAMS p5, p36–37, p51, p76 (official worked Gomory answers), 2025 MAP 1 re-do Q6b (present a valid inequality, EXAMS p292), preprocessing questions (e.g. EXAMS p65) and others in the map.

**Ch 12 · l12-network-flows** (MAP 2). Networks with costs, bounds and supplies/demands; the MCNF model and its dual (potentials); total unimodularity and why LP gives integer flows; the primal network simplex: spanning-tree basis, potentials, reduced costs, entering arc, cycle, Δ, leaving arc (W910 p1–23, worked example p19–23: finish it); feasibility of a given flow (balance at each node, bounds); special cases as MCNF: circulation, max flow, shortest path, transportation, assignment (W910 p24–29). Practice: handwritten notes MCNFN, exercises NFEX, EXR ex 11; EXAMS network-simplex questions p8, p39, p52, p66, p79, p82; 2025 MAP 2 Q3 and MAP 2 re-do Q3 (flow feasibility, EXAMS p285, p297).

**Ch 13 · l13-shortest-paths-and-max-flow** (MAP 2). Label setting (Dijkstra) and label correcting (Bellman–Ford) in the course's [pred, d] label notation; negative arcs; the residual network and Ford–Fulkerson; minimum cut and max-flow = min-cut (W910 p36–48). Ricardo knows these from TDT4120: teach briskly in course notation, focus on the exam formats. Practice: NFEX, EXR ex 7–9; EXAMS 2025 MAP 2 Q1–Q2 (p284), MAP 2 re-do Q1–Q2 (p296), older labelling questions (e.g. p70) and others in the map.

**Ch 14 · l14-transportation-assignment-mst** (MAP 2). Transportation: model, north-west corner start, duals u_i + v_j = c_ij on basic cells, reduced costs, the cycle and Δ (Dantzig's method: W910 p49–52); assignment and the Hungarian algorithm step by step (W910 p53–54); the negative-cycle algorithm in the residual network (W910 p55–56); Kruskal for the MST (W910 p57–60). Practice: NFEX, EXR ex 10; EXAMS p54–55 (2014 Hungarian and transportation, handwritten), 2025 MAP 2 Q4 (MST, p285), MAP 2 re-do Q4 (assignment, p297) and others in the map.

**Ch 15 · l15-multi-objective-optimisation** (MAP 2). Decision vs criterion space; dominance, strong dominance, non-dominated vectors, efficient solutions; detecting efficiency; the bi-objective simplex; the bi-objective network simplex (brief); supported vs unsupported non-dominated vectors; weighted sums and dichotomic search; achievement (reference-point) functions; the ε-constraint method; bi-objective knapsack DP labels; bi-objective shortest-path labelling (W1112 p1–53). Practice: MOEX (with handwritten solutions), EXR ex 12–16; EXAMS p27 (2013 bi-objective simplex), MOO sections p13, p45, p56, p86; 2025 MAP 2 Q5–Q7 (p286–287), MAP 2 re-do Q5–Q7 (p298–299).

**Ch 16 · l16-heuristics-and-metaheuristics** (MAP 2). Heuristics vs exact methods; constructive heuristics (greedy knapsack and its improved version, nearest neighbour TSP); neighbourhoods, local optima, exact neighbourhoods; local search; iterated local search and perturbation; metaheuristics: definition, intensification vs diversification, simulated annealing (move rule, acceptance probability, temperature schedule, TSP sub-tour reversal example), tabu search, genetic algorithms (encoding, crossover, mutation, Gray code) (W1314 p1–43, LS p1–23). Practice: EXR ex 17–23; EXAMS metaheuristic questions p16, p46, p58, p72, p88; 2025 MAP 2 Q8–Q9 (p287–288), MAP 2 re-do Q8–Q9 (p299–300).

## C. Exam-map job (one agent)

Map every paper in `raw/exams/All_Exams_2012_2026.pdf` (300 pages; pages 1–46, 73–88 and 283–300 have text; 47–72 and 89–282 are scans). Output `notes/exam-map.md` (not published):
1. A table of papers: pages, date, kind (partial/final/re-do/MAP 1/MAP 2/MAP re-do), duration, format (open questions / multiple choice), where the answers are (typed / handwritten / ticked boxes / none).
2. Per paper, per question: number, points, chapter number from §A6, a one-line description, and the official answer if readable (for multiple choice, the ticked letters).
3. A summary: how often each chapter's topics appear, split 2012–2015 vs 2016–2026, plus a list of recurring question types.
Method: header strips and contact sheets first (`raw/_extracted/exams/All_Exams_2012_2026/sheet-NN.png`, 6 pages each), then `tools/extract.py --page` / `--pick` only where you need to read details. Don't edit any wiki file; no git.

## D. Practice layer (past papers, patterns, study plan), started 2026-12-06

All 16 chapters exist. Writers of practice pages follow §A1–§A2, §A4–§A5 and §A7 with these changes:
- **Read first:** `CLAUDE.md` §3–§9 (page templates in §7, triage in §8), `notes/exam-map.md` (every paper and question, with chapter tags, pattern codes and official answers), and `wiki/exam-patterns.md` once it exists. You may skim one or two chapters for voice; don't read all sixteen.
- **Allowed edits:** only the files your brief names, plus your own figure script. In particular you may add links to your new pages in `wiki/exam-patterns.md` ("Past questions" lists) and in the "Practice" section of the chapters your questions belong to, if your brief says so. No git.
- **Past-paper pages** (`wiki/practice/exams/<kind>-<date>.md`, e.g. `map1-redo-2025-11-05.md`, `partial1-2012-11-05.md`): the CLAUDE.md §7 template, one `## QN` section per question (use the paper's own numbering, e.g. `## I.2` or `## Q5`). Frontmatter `type: exam` per §6. Paraphrase every question, keep every number, never copy wording; redraw figures as tables, Mermaid or a short description (never embed scans). Read the official answers from the page images (ticked boxes, cover tables, handwriting: text extraction misses them). Then explain **why** each option is right or wrong. If a chapter already works the question in full, keep the page's answer short and link that chapter section (`[[l13-shortest-paths-and-max-flow#3. ...|Chapter 13 §3]]`) instead of re-deriving it. Recompute every number with an exact-fraction script. Label corrections and disagreements "Claude:". Use inline citations `[EXAMS pN]`.
- **Top of each past-paper page:** a short abstract callout: date, kind, duration, points, what it covers, which questions are worth doing first, and a link to [[exam-patterns]].
- **Length:** no prose-word target; tables and folded answers are fine. `tools/readability.py` applies to lecture pages only; still keep paragraphs short.
- **Self-check:** §A5 items 1, 2 and 4 (numbers, sources, `tools/check_links.py`, `bash site/build.sh`). Skip the reader pass.
- Scratch dir: `/private/tmp/claude-501/s/920182008847/scratchpad/<job>/`.

Order: (1) `exam-patterns.md` + `study-plan.md` + `practice/index.md`; (2) the 2025 papers; (3) 2024; (4) 2023; (5) 2022 MAPs and the 2021/2022 exams; (6) the 2012–2020 open-question papers (format to be decided with Ricardo: full pages or a compact index).
