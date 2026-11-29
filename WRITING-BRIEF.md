# Writing brief: lecture walkthroughs that replace the lectures

Status: **approved by Ricardo, 2026-11-29**. Its rules are now in this repo's `CLAUDE.md` (§3, §4, §7, §9), and every writer agent for lecture pages gets §C below as its prompt.

---

## A. Diagnosis: why the game-theory lecture pages are hard to read

### What the pages look like (measured on `game-theory/wiki/lectures/l01–l07`)

| Measure | Value | What it means |
|---|---|---|
| Words per lecture page | 536–926 | A 48–104-slide deck squeezed into a 4-minute read |
| Words per slide covered | ~8–17 | Each slide gets about one sentence |
| Citations | one every ~25–35 words (2.8–4.2 per 100 words) | A `[L5 p13–14]` bracket in nearly every sentence |
| New bold terms | 13–33 per page, one every ~30–50 words | A new concept every two sentences |
| Longest paragraph | 69–130 words | Walls of text that each carry 6–10 claims |
| Average sentence length | 13–16 words | Sentences are short, so length is **not** the problem |

The sentences are short, but each one carries a new fact. That makes the prose telegraphic: it reads like revision notes for someone who already attended the lecture, not like a teacher explaining it to someone who didn't.

### The seven concrete problems

1. **Summary, not teaching.** L5 §2 covers Cournot in one 130-word paragraph with 9 claims and 8 citations. It names "reaction function", "strategic substitutes" and "residual demand" but never explains them. A student meeting Cournot for the first time learns the words, not the idea.
2. **The teaching was moved out to topic pages.** Every lecture section ends with "→ [[cournot]]". The two-entry-points rule (CLAUDE.md §5) plus avoiding duplication turned lecture pages into tables of contents with prose glue. The topic pages are recipe cards (method, exam hits, traps), so the gentle explanation exists **nowhere**.
3. **Results without working.** "P = 52 − 2Q, MC = 4 gives q = 8 each, P = 20, π = 128." No steps, no why. Worked examples appear only on topic pages, and even there in compressed form.
4. **Terms and symbols used before they're defined.** For example, $(P - MC_i)/P = s_i/\varepsilon$ and $L = H(1+\alpha)/\varepsilon$ appear in passing, with $s_i$, $H$ and $\alpha$ never introduced. For a reader with no micro background (stated in §0!), every undefined term is a dead end.
5. **Citation clutter.** Per-sentence citations (§4: "cite at the end of the sentence") break the reading flow and make prose look like a reference list. They serve the verifier, not the reader.
6. **Slide-tour narration.** Headings carry slide ranges ("## 3. Bertrand (p22–29)"), and sentences describe what the slides contain ("The slides then discuss…", "is the slides' example"). The page narrates the deck instead of teaching the subject.
7. **No learning scaffolding.** There's no "why should I care" opener, no intuition before formulas, no pause-and-check questions, no recap at the end and no figures on lecture pages. The abstract callout tries to do triage, exam statistics and a summary in four dense lines.

### Root causes in the conventions and process

- **§0/§3 "Efficiency first" was read as "be brief".** Efficiency should mean *teach only what's examined*, not *compress what's taught*.
- **§7's lecture template** gives a whole section one parenthesis ("teach it: plain words, formulas, a small example, citations"), with no length, structure or tone guidance. Meanwhile the `hours: 5` field promises five hours of material on a page that takes four minutes to read.
- **§4's per-sentence citations.**
- **§9's verifiers check accuracy only.** No one checked whether a student could learn from the page.
- **Process: 54 pages in one session.** The token budget pushed every page toward compression.

---

## B. The plan for the OR wiki

### B1. Page architecture: the lecture page is the textbook

- **Lecture pages carry the full teaching.** One page = one teaching unit, a 1–2 hour study session (reading plus the check questions). Big decks get split; for example, the 118-slide LP review becomes three pages.
- **Topic pages become revision cards** (short): the recipe in 5–10 steps, the formula box, how the MAP asks it (with real paraphrased questions), traps, and **links back into the lecture section** that teaches it (`[[l03-simplex-method#3. The first pivot|full explanation]]`). They never re-teach and never replace the lecture.
- This removes the duplication pressure that hollowed out the game-theory lecture pages.

### B2. Proposed lecture pages for OR (15 teaching units)

| Page | Teaches | Main sources | MAP |
|---|---|---|---|
| l01 How OR works and how this course is graded | What a model is, decision variables / constraints / objective, the grading route | W1-2 p1–55 | — |
| l02 Linear programming I: models and the graphical method | Writing an LP, forms and transformations, feasible region, corner points, gradient method | LP review p1–36, W1-2 p50–64 | 1 |
| l03 Linear programming II: the simplex method | Slack variables, basic solutions, dictionaries, the tableau, pivoting, special cases | LP review p37–73, W1-2 p65–68 | 1 |
| l04 Linear programming III: duality and shadow prices | Building the dual, weak/strong duality, complementary slackness, economic meaning | LP review p74–108, W3-4 p17–32 | 1 |
| l05 Re-optimising: new constraints and the dual simplex | Adding a constraint to an optimal tableau, the dual simplex | LP review p109–116, W1-2 p74–79 | 1 |
| l06 Building a MILP model | The sets → parameters → variables → constraints → objective recipe, standard models (knapsack, assignment, set cover, facility location, TSP with MTZ, scheduling, lot-sizing) | W3-4 p1–16, W1-2 p80–98, CPLEX examples | 1 |
| l07 Modelling tricks: logic, big-M and linearisation | Products of binaries, either-or, implications, fixed costs, min-max, piecewise linear, fractional, CNF | W3-4 p35–92 | 1 |
| l08 Combinatorial problems and the knapsack by dynamic programming | Enumeration trees, the DP layered network and labels | W5-6 | 1 |
| l09 Branch-and-bound | Relaxation and bounds, branching, the three pruning rules, re-optimising with the dual simplex | W7-8 p1–31 | 1 |
| l10 Cutting planes, branch-and-cut and preprocessing | Valid inequalities, Chvátal–Gomory, Gomory cuts from the tableau, preprocessing logic | W7-8 p32–61 | 1 |
| l11 Network flows and the network simplex | MCNF model, potentials, reduced costs, the cycle pivot | W9-10 p1–31 | 2 |
| l12 Shortest paths and maximum flow | Dijkstra, Bellman–Ford labels, Ford–Fulkerson, residual network, minimum cut | W9-10 p36–48 | 2 |
| l13 Transportation, assignment and spanning trees | Transportation duals and cycles, the Hungarian method, Kruskal | W9-10 p49–60 | 2 |
| l14 Multi-objective optimisation | Dominance, efficiency, bi-objective simplex; supported vs unsupported, weighted sums, ε-constraint, achievement functions, bi-objective labels | W11-12 | 2 |
| l15 Heuristics and metaheuristics | Greedy and nearest-neighbour, neighbourhoods and local optima, local search, SA, tabu search, GA | W13-14, Local Search | 2 |

> **Update 2026-11-29:** the sample chapter l03 grew past the 400-line cap after the verifier fixes, so it was split per §C4 into Chapter 3 (the idea and the algebra) and Chapter 4 (the tableau, reading it, special cases, minimisation, multiple-choice practice). Every later chapter number shifts by one; the current list is `wiki/lectures/index.md`.

MAP column: what each MAP covered in 2025/26 (MAP 1 = modelling + solving MILP, MAP 2 = networks + multi-objective + heuristics), from the 2025 MAPs on pages 283–300 of `All_Exams_2012_2026.pdf`. Those MAPs were 30 minutes, 20 points, mostly multiple choice with negative marking within each group. Re-dos are on 27 Jan 2027.

### B3. Quality gates (so the problem can't creep back)

1. **Sample page first.** I write **one** lecture page (proposal: l03, the simplex method: hard, central, and you've never seen it) and you approve the tone before I write the other 14.
2. **Readability lint** (`tools/readability.py`, added to the §9 checklist), per lecture page:
   - citations ≤ 1 per 100 words in prose;
   - no paragraph over 90 words;
   - every bold term is defined in the same or the next sentence, or listed in "Words to know";
   - every `##` section contains a worked example, a figure/table or a check question;
   - no slide ranges in headings and no "the slides…" narration.
3. **Reader verifier** (a new verifier role next to the fact verifiers). An agent reads the page as you (prior knowledge from §0, no LP, no OR), cold, and reports the **first place it would get lost** in each section: an undefined term, a skipped step, a missing "why", an example that comes too late. Writers fix, then the fact verifiers run as before.

### B4. Changes to CLAUDE.md for this repo (§1–§9 differ from the pilot, so they need your OK)

- **§3 Writing rules:** add the voice and structure rules from §C.
- **§4 Citations:** in lecture walkthroughs, cite **once per section or subsection** on a closing *Sources:* line. Keep inline citations only for exam facts (points, official answers, dates) and numbers copied from the sources. Past-paper and topic pages keep inline citations.
- **§7 Templates:** the new lecture template (§C3) and the slimmer topic card.
- **§9 Verification:** add the readability lint and the reader verifier.

---

## C. The writer prompt (given verbatim to every writer agent for lecture pages)

> You're writing one chapter of a self-study textbook that **fully replaces** an IST lecture for a student who never attended it. The reader is Ricardo: a smart 3rd-year engineering/management student who knows calculus, linear algebra, statistics and algorithms (Dijkstra, MST and max flow from TDT4120), but has **never seen linear programming, the simplex method, duality or integer programming**. He studies alone on weekends after a full-time job, so the page must be pleasant to read, easy to follow, and never make him look things up elsewhere.
>
> **C1. Voice**
> - Write like a patient tutor sitting next to him: second person ("you"), warm, plain English, no filler. Explain *why* before *how*.
> - One idea per paragraph, 2–5 sentences, at most ~90 words. Use connective words ("so", "because", "this means", "notice that") so each sentence follows from the last.
> - Define every term the first time it appears, in plain words, before using it. Bold a term only where it's defined. Never introduce two new terms in one sentence.
> - Introduce every symbol in words right before the formula that uses it. After any formula, say in one sentence what it means.
> - **Concrete before general.** Show a small numeric example first, then name the pattern, then give the general formula (if the exams need it).
> - Don't narrate the slides ("the slides show…", slide ranges in headings). Teach the subject; the *Sources:* lines carry the slide mapping.
> - Prefer a better explanation or order than the slides when one exists, and say so in a `> [!tip] Claude's take` callout.
>
> **C2. Each section follows this teaching beat**
> 1. **The question.** What problem this solves, in one or two sentences, ideally with a tiny story ("You run a small factory…").
> 2. **The intuition.** The idea in plain words, with a picture where possible: a redrawn graph, a Mermaid diagram, a table.
> 3. **The method.** Numbered steps; every symbol defined.
> 4. **Worked example, fully worked.** Every step and every arithmetic line shown, with a short "why" for each step. Tableaus as Markdown tables with the pivot marked; branch-and-bound trees and networks as Mermaid or SVG. Prefer the slides' or a past MAP's numbers.
> 5. **What just happened.** A two- or three-sentence recap, plus the most common confusion.
> 6. **Check yourself.** One or two short questions with the answer in a folded callout (`> [!question]- Check yourself`). Use past-MAP style where possible.
> 7. **How the MAP asks this.** One line plus a link to a real past question.
> 8. *Sources:* one line with the citations for the section.
>
> **C3. Page template**
> ```
> > [!abstract] In this chapter (max 4 short lines: what you'll learn, why it matters, MAP 1/2, time needed)
> ## Before you start          (prerequisites as links, 1–3 bullets; skip if none)
> ## What you'll be able to do (3–5 bullets phrased like exam tasks: "Pivot a simplex tableau by hand")
> ## 1. <plain-language title>  (teaching beat, §C2)
> ## 2. ...
> ## Putting it together       (one end-to-end example combining the sections, if the MAP chains them)
> ## Key takeaways             (5–7 bullets)
> ## Words to know             (term → one-line definition; every bold term on the page)
> ## What to skip              (slides not worth MAP time, and why)
> ## Practice                  (links to past-MAP questions and exercises for this chapter)
> ## Slide map                 (which slides each section covers, for cross-checking)
> ```
>
> **C4. Length.** Write as much as the teaching needs and no more: typically 2,500–4,500 words, under 400 lines. Over 400 lines means the unit is two chapters, so split it. The `hours` field must match: about 1 hour of study per 2,000 words plus the check questions.
>
> **C5. Accuracy rules (unchanged from CLAUDE.md).** Everything about course content comes from `raw/_extracted/`, never from memory. Your own examples, derivations and opinions are labelled "Claude's example" / "Claude's take". Redraw figures; never embed slide images. Paraphrase exam questions. No bare `$` for money.
>
> **C6. Before you hand in,** reread the page as Ricardo would and check: Could he follow every step without the slides? Is any term used before it's defined? Does every section have an example, a figure or a check question? Is any paragraph a wall? Run `tools/readability.py` and `tools/check_links.py`.

---

## D. Before and after (the Cournot paragraph from game-theory L5 §2)

**Before** (current page, 130 words, 8 citations):

> Homogeneous product. Firms pick quantities at the same time, and price clears the market [L5 p10]. Each firm maximises profit taking the rival's output as given, which gives a **reaction function**. The equilibrium is where the reaction functions cross [L5 p11–12]. Slide example: $P = 52 - 2Q$, $MC = 4$, gives $q = 8$ each, $P = 20$, $\pi = 128$ [L5 p13–14]. Quantities are **strategic substitutes** (reaction functions slope down) [L5 p15–16]. …

**After** (the target style):

> Picture two firms selling the same product, say cement. Each morning, each firm decides how much to produce *without knowing* what the other will do. Whatever the two produce together goes to market, and the price falls until everything is sold. This setting is the **Cournot model**: firms compete by choosing *quantities*, at the same time.
>
> How should firm 1 decide? It can't control firm 2, so it asks a conditional question: "*if* firm 2 produces $q_2$, what's my best output?" The answer, written as a formula in $q_2$, is firm 1's **reaction function**: its best response to every possible choice of its rival.
>
> Let's find it with numbers. Demand is $P = 52 - 2(q_1 + q_2)$ and each unit costs 4 to make. Firm 1's profit is revenue minus cost:
>
> $$\pi_1 = (52 - 2q_1 - 2q_2)\,q_1 - 4q_1.$$
>
> Treat $q_2$ as a fixed number and set the derivative with respect to $q_1$ to zero: $48 - 4q_1 - 2q_2 = 0$, so $q_1 = 12 - q_2/2$. Read it out loud: *for every extra unit firm 2 makes, firm 1 makes half a unit less.* …
>
> *Sources: [L5 p10–16]*

Same facts, same exam depth. The difference is that the student now understands *why* the reaction function exists and how to derive it.

---

## E. Decisions for Ricardo

1. **Architecture:** lecture pages teach and topic pages become short revision cards that link back (B1)? *Recommended: yes.*
2. **Citations:** one *Sources:* line per section in lecture walkthroughs, inline only for exam facts (B4)? *Recommended: yes.*
3. **Sample first:** I write l03 (simplex) fully, you review the tone, then I write the rest (B3.1)? *Recommended: yes.*
4. **Game theory:** once the OR sample is approved, rewrite the game-theory lecture pages in the same style? (A separate piece of work, after this one.)
