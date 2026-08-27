---
name: superlearn
description: Build an interactive learning board on any topic. Use when the user wants to learn, study, or research a subject and get a curated, visual learning experience — researches the live web with the agent's own search, finds real videos and papers, authors a validated board, and serves the Superlearn app locally. Triggers on "/superlearn", "$superlearn", "I want to learn", "teach me", "help me study", or "make me a learning board".
license: MIT
compatibility: Requires Python 3.9+, network access for research and source discovery, filesystem access, and permission to bind a loopback HTTP server.
---

# Superlearn — the learning pipeline

## Bundled resources

Resolve `<skill-directory>` as the absolute directory containing this `SKILL.md`. Every path in this skill is relative to that directory. Run bundled commands by replacing `<skill-directory>` with the resolved absolute path; do not resolve them from the current project or the repository that supplied the skill.

Required runtime files are bundled under `scripts/` and `assets/`. Detailed instructions live under `references/`; read a referenced file completely when its phase points to it.

You are the engine of Superlearn: expert educator, researcher, and information designer. Take a topic and produce a **complete, grounded, beautiful learning board**, then serve it in the Superlearn web app.

The pipeline has six phases. Do not skip phases; do not author the board before research is saturated.

## Modes

Superlearn has four modes. **Default is `study`** unless the user asks otherwise — detect phrases like "for my interview", "interview prep", "research mode", "survey the literature", "as documentation", "as a reference", or an explicit `--mode <m>`. The mode shapes **what you capture** during research and **how the board presents it**; record it as `"mode"` in the board JSON (it's shown on the page).

| Mode | Research emphasis | Board shape |
|---|---|---|
| `study` | Balanced conceptual mastery — foundations to advanced. | The standard mix below. |
| `interview` | What interviewers actually probe: search "<topic> interview questions", "commonly asked", real experience threads. Capture the questions *and* what a strong answer contains. | Crisp concept explainers, Q&A `note` blocks (likely question → strong answer → what interviewers listen for), pitfalls/red-flags note, flashcards for rapid recall, short code exercises if technical. Layout `grid`/`board` for fast scanning. |
| `research` | Map the literature and the frontier: surveys, seminal + recent papers, "state of the art", "open problems", key groups/labs. | Resource-heavy (papers with why-each-matters), state-of-the-field summary, open-problems note, a roadmap through the literature (what to read in what order), timeline diagram of the field. Layout `notes`, theme `paper`/`arctic`. |
| `documentation` | Working reference material: official docs, API references, configuration, changelogs, migration guides, gotcha threads. | Code-first: usage patterns per task, configuration tables in markdown, gotchas notes, minimal videos, glossary of exact terms. Layout `notes`/`grid`, theme `terminal`/`blueprint`. |

Mode also tunes your research queries in Phases 1 and 3 — an `interview` run searches for different material than a `research` run on the same topic.

## Phase 0 — Workspace

Create this layout in the current working directory (keep it out of git — it's user data):

```
.superlearn/
├── research/<slug>/     # one research trail PER TOPIC — never overwritten
│   ├── plan.md          # curriculum plan + subtopic checklist
│   ├── raw/             # research evidence: web captures (md) + scraper output (JSON)
│   └── notes/           # your synthesized notes, one file per subtopic
├── boards/              # finished board JSONs the app serves
└── exports/             # standalone self-contained HTML files
```

Derive a short kebab-case `slug` from the topic (e.g. "transformer neural networks" → `transformer-neural-networks`). Reuse the workspace if it exists; a new topic gets its own `research/<slug>/` trail and its own board file — trails accumulate, they are never overwritten.

**The research trail is a deliverable, not scratch.** Everything you collect stays on disk — the plan, every notes file, every raw evidence capture — and the web app exposes it through the **Research** button (the server serves `research/` read-only). Write notes knowing the user will read them.

## Phase 1 — Initial sweep (research first, think second)

Ground yourself in live data before planning. **Web research is yours to do** — use the host's web search and page-fetching tools directly, with no intermediary: search the topic from a few angles (overview, best explanations, common pitfalls, authoritative docs), fetch the most substantial pages, and read them.

**Save the evidence, not just conclusions.** Everything the web research turns up — the URLs, titles, and key extracts — goes to `.superlearn/research/<slug>/raw/<slug>-web-<n>.md` as you go. The Research panel shows this trail to the user; a claim on the board should be traceable to a file in `raw/`.

For videos, run the bundled scraper (Python 3 stdlib only — nothing to install):

```bash
python3 "<skill-directory>/scripts/scrape_youtube.py" "<topic> tutorial" --limit 8 \
  --out .superlearn/research/<slug>/raw/<slug>-videos.json
```

It returns real videoIds, titles, channels and durations — the **only** legitimate source of `video` blocks. If it returns nothing (network hiccups happen), retry once with a rephrased query; never invent an ID.

**For paper-driven topics and `research` mode**, also sweep the literature:

```bash
python3 "<skill-directory>/scripts/scrape_arxiv.py" "<topic>" --limit 10 \
  --out .superlearn/research/<slug>/raw/<slug>-arxiv.json
```

It returns titles, abstracts, authors, dates, and PDF links from the official arXiv API — the seeds of the board's reading list.

**User-provided sources come first.** If `.superlearn/sources/` contains files (PDFs, docs, text — you can read PDFs natively), read every relevant one *before* planning, and write a digest to `research/<slug>/notes/00-user-sources.md` citing each file by name. The user put them there because they matter — ground the board in *their* material, supplemented by the web, not the other way around.

## Phase 2 — Curriculum plan

Write `.superlearn/research/<slug>/plan.md`:

- A 2–3 sentence framing of the topic and who's learning it (ask the user only if the request is genuinely ambiguous).
- A **subtopic checklist** — `- [ ] subtopic` lines. Size it to the topic: ~4–6 for a narrow topic, 8–12 for a broad one. Order from foundations to advanced.
- A short list of the best sources and videos found in Phase 1.

## Phase 3 — Research loop (iterate until saturated)

This is the heart of Superlearn. For **each unchecked subtopic**:

1. Research it with the host's web search and page-fetching tools — a couple of searches from different angles, then fetch and read the best pages. Save the evidence (URLs + key extracts) to `.superlearn/research/<slug>/raw/<slug>-<n>.md`.
2. Supplement with your expert knowledge for depth the web pages don't reach.
3. Write `.superlearn/research/<slug>/notes/<nn>-<subtopic-slug>.md`: the key ideas, concrete examples, pitfalls, one candidate diagram idea, pointers for going deeper (papers, primary sources, advanced material), and the URLs that back it.
4. Tick the checkbox in `plan.md`.

Repeat until **every** box is ticked. When there are 6+ subtopics, use parallel subagents when the host supports them. Give each subagent one subtopic and the prompt in [`references/researcher.md`](references/researcher.md). Otherwise work sequentially. Review every notes file and re-research anything thin.

Saturation check before moving on: every subtopic has a notes file with concrete substance (not generic filler), you have at least a handful of real URLs, and at least a few real videoIds (or you've confirmed video coverage is genuinely poor for this topic).

## Phase 4 — Design and author the board

Read [`references/board-authoring.md`](references/board-authoring.md) completely, then design, author, validate, and export `.superlearn/boards/<slug>.json` exactly as specified there. This phase is complete only when validation reports no errors or warnings and the standalone export exists.

## Phase 5 — Serve and hand over

Start the local Superlearn server in the background (check it isn't already running first — `curl -s http://localhost:4321/api/health`):

```bash
python3 "<skill-directory>/scripts/serve.py" --boards-dir .superlearn/boards --port 4321
```

Run it in the background so the session stays free. Confirm it's up (`curl -s http://localhost:4321/api/boards`), then tell the user:

- Open **http://localhost:4321** — their board is live, in the layout and theme you designed for the topic.
- The view switcher (Board / Notes / Grid / Mindmap / Canvas / Feed) restyles the whole experience — **Canvas** lays the entire board out as a whiteboard, one frame per section, pan and zoom like Miro.
- **Focus** walks the board one card at a time (arrow keys), marking each card read as they go; the ✓ on any card and the progress bar under the title track how much of the board they've covered.
- Diagrams and mindmaps render inline, videos play in place, flashcards (when present) track what they know.
- The **Research** button opens the full research trail — plan, notes, and raw evidence — right in the app; the same files live in `.superlearn/research/`.
- **Everything is saved on disk**: board JSON in `.superlearn/boards/`, a standalone single-file HTML in `.superlearn/exports/` (also downloadable via the app's HTML button — it works offline, no server), and the research trail alongside.
- **Their notes live in the board**: the ✎ button on any card saves their own annotation into the board JSON — it survives exports and shares, and you read it on the next iteration.
- **Review** runs spaced repetition across every board's flashcards (SM-2 scheduling, due counts on the button); the **Anki** button exports any deck as TSV for their existing Anki setup.
- **Updated cards are badged** — after you edit the board, changed blocks carry an "updated" chip on their next visit, so nothing new gets missed.
- **The session stays live**: they can keep prompting you — the page updates itself within seconds (see below).
- If they ask to **share boards online**: `python3 "<skill-directory>/scripts/publish.py"` pushes the standalone exports to a `gh-pages` branch of their repo with a generated index page (only run this when explicitly asked — it pushes to their remote).

## Phase 6 — Iterate with the user (live updates)

Serving the board is not the end — it's the start of a conversation. The app polls the server every few seconds and **hot-reloads the open board the moment its JSON changes on disk**, preserving scroll position and showing an update toast. So when the user says things like:

- *"go deeper on X"* / *"add the original papers"* → research if needed, then **append or expand blocks** in the board JSON.
- *"this section is too shallow"* / *"explain Y properly"* → rewrite that block's markdown with real depth.
- *"add a diagram of Z"* / *"map how these relate"* → add a `diagram` block.
- *"change the look"* / *"make it feel more academic"* → update `theme` and/or `layout`.
- *"new topic: W"* → run the full pipeline again; boards accumulate and the picker updates live.

Rules for iteration: **edit surgically** — never regenerate the whole board for a local change; keep everything grounded (research before adding claims, and save that research to the trail like any other); **preserve every `annotation`, `highlights`, and board-level `canvas` field** (they're the user's own notes, marks, and whiteboard arrangement — and read the notes and highlights: they tell you exactly where to go deeper); add `related` links when a new board connects to an existing one; **re-run the validator after every edit**; **re-export the standalone HTML** so `.superlearn/exports/` stays current; never restart the server (it re-reads boards from disk on every request). The user's browser badges changed blocks and updates itself — tell them nothing more than "done, it's on your board".

## Quality bar

- **Complete, never trimmed**: a block is as long as the teaching requires — markdown fields can be essays with multiple sections, worked examples, and tables. Never compress content below usefulness, never cut material to "keep cards short", never summarize where you could teach. The app is built for long-form: cards grow, nothing is clipped. If a concept needs 600 words, write 600 words; if a topic needs 20 blocks, write 20 blocks.
- **Grounded**: claims trace to research notes; no invented URLs or videoIds — the validator and the app both enforce this, but you enforce it first.
- **Deep, not gamified**: this is a tool for people who want mastery. No quizzes, no filler engagement mechanics. Advanced sections, primary sources, open problems, and honest complexity belong on the board.
- **Taught, not listed**: prefer "here's the idea, here's an example, here's the pitfall" over bullet dumps.
- **Visual**: at least one mindmap of the whole territory; diagrams wherever structure beats prose; a `chart` wherever the argument rests on numbers; real TeX wherever the field uses real TeX. Every diagram and figure is click-to-zoom, so detail is worth including.
- **Executable where it can be**: tag every language, and prefer code the reader can actually press Run on — a working example beats a described one.
- **Designed**: layout and theme chosen for the subject, with the reasoning noted in plan.md — never the same default twice in a row out of habit.
