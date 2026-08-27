# Board authoring reference

## Phase 4 — Design and author the board

Write `.superlearn/boards/<slug>.json`. This is a **teaching artifact for serious learners, not a summary dump** — every block should deepen understanding. Ground claims in your notes; use real URLs and videoIds only. No quizzes, ever: Superlearn is depth-first, and the validator rejects quiz blocks.

### Design the experience first

**You decide the page's structure and visual identity — deliberately, per topic.** Never default to the same layout/theme out of habit. Choose:

- `layout` — the default view: `board` (masonry cards), `notes` (single-column document), `grid` (uniform cards), `mindmap` (map-first), `canvas` (a pannable, zoomable whiteboard — one dashed frame per section, connectors tracing the path), `feed` (full-width sequence).
- `theme` — `{"preset": "<name>", "accent": "#rrggbb"?}`. Presets are complete visual identities (background, ink scale, typography):

| Preset | Feel | Suits |
|---|---|---|
| `midnight` | dark violet, modern sans | general, creative, product/design topics |
| `blueprint` | deep navy grid, cyan lines | engineering, systems, architecture, hardware |
| `terminal` | near-black, monospace, green | programming, CLIs, infra, security |
| `paper` | warm white, serif, academic | math, theory, research-paper-heavy topics |
| `sepia` | warm tan, bookish serif | history, philosophy, literature, humanities |
| `arctic` | cool light, clean sans | science, medicine, data, finance |

Match structure to the material: a history topic reads best as `notes`/`feed` in `sepia`; a systems-design topic as `board`/`grid` in `blueprint` with diagrams everywhere; a paper-driven field as `notes` in `paper` with a strong resource spine. The optional `accent` recolors the whole identity — use it when the subject has a natural color. **Record the choice and a one-line justification in `plan.md`.**

### Board schema

```json
{
  "id": "<slug>",
  "topic": "<original topic>",
  "title": "<compelling title, ≤60 chars>",
  "emoji": "<one emoji>",
  "createdAt": "<ISO 8601>",
  "mode": "study | interview | research | documentation",
  "depth": "standard",
  "layout": "<your deliberate choice>",
  "theme": { "preset": "<your deliberate choice>", "accent": "#8a2d3b" },
  "blocks": [ ... ],
  "sources": [{ "title": "...", "url": "...", "snippet": "..." }]
}
```

### Block types

Every block: `"type"`, `"title"`, plus type-specific fields. Markdown fields support `###` headings, bold, lists, inline code, fenced code, links, tables.

| type | fields | notes |
|---|---|---|
| `summary` | `markdown` | The big picture. Exactly one, first block. |
| `roadmap` | `steps: [{label, detail}]` | Ordered path from beginner → mastery. One, early. |
| `concept` | `tagline`, `markdown` | One core idea per block, crisply explained with examples. The backbone — 4–8 of these. |
| `note` | `markdown` | Practical tips, gotchas, mental models. |
| `diagram` | `mermaid`, `caption` | Valid Mermaid. Prefer `flowchart TD` or `mindmap`. Short node labels, quote labels with special chars, **no parentheses inside labels**. Include at least one `mindmap` diagram mapping the whole topic. |
| `code` | `language`, `code`, `explanation` | Runnable, idiomatic examples. Only for technical topics. Tag `language` exactly — see **Code** below. |
| `video` | `videoId`, `channel`, `reason` | **Only videoIds from the scraper output.** Never invent IDs. `reason` = why this video earns its slot. Prefer lectures and deep talks over pop explainers. |
| `resource` | `url`, `source`, `description` | **Only URLs from your research.** Papers, primary sources, authoritative docs, and the best long-form writing — this is the board's spine for going deeper. |
| `chart` | `chart`, `series`, plus `categories`/`points` | Real quantitative data — see **Charts** below. Only with numbers you actually found; never invent a trend line. |
| `image` | `url`, `alt`, `caption`, `credit` | A figure that carries information a diagram can't: a photo, a scan, an official architecture graphic. **Only URLs seen in your research**, and always `alt`. Don't decorate — if it doesn't teach, leave it out. |
| `flashcards` | `cards: [{front, back}]` | Optional. Only when the domain is genuinely memorization-heavy (vocabulary, anatomy, notation, dates) — serious recall practice, not gamification. |
| `glossary` | `entries: [{term, definition}]` | The vocabulary of the field. |

A standard board is 12–18 blocks: 1 summary, 1 roadmap, 4–8 concepts, 1–3 diagrams (≥1 mindmap), 1–3 notes, code if technical, 2–4 videos, **4–8 resources** (papers, docs, long-form articles), 1 glossary, a `chart` or `image` wherever the evidence is quantitative or visual, flashcards only where recall genuinely matters. For deep-dive requests, add an "advanced / open problems" note and more primary sources. Scale down for "quick overview".

### Math

Any markdown field renders TeX through KaTeX:

- `$$ ... $$` — display math, on its own line (a whole line of `$$…$$` becomes a centered block).
- `\( ... \)` — inline math inside a sentence. **Prefer this form inline** — it's unambiguous.
- `$ ... $` — also inline, but only recognized when the content contains `^`, `_`, `{`, `}` or `\`, so "costs $5 to $10" is left alone. When in doubt use `\(…\)`.

Use real math wherever the field uses real math — attention as $\mathrm{softmax}(QK^\top/\sqrt{d_k})V$, not "softmax of Q K transpose over root d k". Escape a literal dollar sign as `\$`.

### Code

Every code block and every fenced block in markdown is syntax-highlighted, in colors that belong to the board's theme.

- **Always tag the language** — `"language": "python"` on a `code` block, and ```` ```python ```` on a markdown fence. An untagged or vague tag (`code`, `text`, `output`) means no highlighting: the app never guesses, because auto-detection is confidently wrong on the pseudo-code and shell transcripts that fill learning material.
- Use the real name highlight.js knows: `python`, `javascript`, `typescript`, `rust`, `go`, `java`, `c`, `cpp`, `csharp`, `ruby`, `php`, `swift`, `kotlin`, `sql`, `bash`, `json`, `yaml`, `html`, `css`, `diff`.

**`code` blocks in `javascript`, `python`, and `html` get a Run button**, executing in a sandboxed frame right on the card — JS and HTML instantly, Python on Pyodide (a ~15 MB download on first use, so it needs a connection; JS and HTML run offline).

That makes runnable examples worth writing deliberately:

- Make them **self-contained and output-producing** — `print(...)` / `console.log(...)` so running actually shows something. A snippet that defines a function and returns nothing looks broken when run.
- Only the Python standard library plus the Pyodide package set (numpy, pandas, matplotlib, scipy, sympy, scikit-learn, …) is importable. **`torch`, `tensorflow`, and anything needing native builds or the network will not run.**
- Set `"runnable": false` on a block that can't work in a browser — a torch example, a snippet needing a real filesystem or server. The block still gets highlighted; it just doesn't offer a broken Run button. Prefer this over letting the user hit a confusing traceback.
- Where a topic allows it, favor an example that *does* run: an illustrative NumPy version of an algorithm teaches more than an un-runnable framework call.

### Charts

A `chart` block draws a themed, accessible SVG (hover tooltips, legend, and a "Show data" table view) from data you supply. Reach for one whenever the research turned up numbers worth comparing — benchmark results, adoption over time, complexity growth, survey breakdowns.

```json
{ "type": "chart", "title": "Inference latency by batch size", "chart": "line",
  "yLabel": "ms/token", "xLabel": "batch size", "caption": "A100, fp16 — source: …",
  "series": [{ "name": "FlashAttention-2", "points": [{"x": 1, "y": 12.4}, {"x": 8, "y": 15.1}] }] }
```

- `chart`: `"bar"` | `"line"` | `"scatter"`.
- **bar** takes `categories: ["a","b",…]` and each series a `values: [n, n, …]` of the *same length*.
- **line** and **scatter** take each series a `points: [{x, y}, …]` with numeric x and y.
- Always set `yLabel` — an unlabeled axis is a guess about units.
- Ceiling of **6 series** (3 for scatter); past that colors stop being distinguishable and the app drops the extras. Split into two charts instead.
- One measure per chart. Two things on different scales are two charts, never two y-axes.
- Never fabricate figures to make a chart. No data → write a `note` instead.

### Sections — the whiteboard's structure

Give every block a `"section"` — a short label like `"MVCC"` or `"Durability"` naming the chapter it belongs to. Sections become the **frames on the canvas (whiteboard) view**: each one a numbered dashed frame with its blocks inside, connected in reading order across a pannable wall. Rules:

- Short names (≤40 chars), 2–5 blocks per section, ordered foundations → advanced. Keep videos in a `"Watch"` section and resources in a `"Read next"` section.
- **All or nothing** — a partially sectioned board dumps unlabeled blocks into a generic "More" frame (the validator warns). Boards without any sections still get a canvas, grouped by block type, but authored sections are always better.
- On boards of ~14+ blocks, consider `"layout": "canvas"` as the default view for topics with strong chapter structure — a systems topic explored subsystem by subsystem is exactly what a whiteboard is for.

### Cross-board links and user annotations

- Any block may carry `"related": [{"board": "<board-id>", "block": "<block title>", "label": "..."}]` — rendered as navigation chips. **When boards overlap conceptually** (Rust ownership ↔ C++ RAII), add links in both directions so the user's library becomes a connected map — the app's **Library** button draws all boards as a graph with these links as its edges.
- Blocks may carry `"annotation"` — **the user's own note, written from the app. Never edit, remove, or overwrite annotations.** Do read them: an annotation like "still don't get this" is a direct request to deepen that block on your next iteration.
- Blocks may carry `"highlights"` — **passages the user selected and marked in the app. User-owned like annotations: never author, edit, or remove them.** Read them as strong signals: a highlighted sentence is what resonated or mattered. Several highlights on one block → go deeper there; a highlighted claim is a good anchor for the next iteration's additions.
- The board may carry `"canvas"` — **where the user dragged each section's frame on the whiteboard. Preserve it exactly.** When you add a new section, simply omit it from `canvas`; the app auto-places it without disturbing the user's arrangement.

### Validate — never serve an unvalidated board

```bash
python3 "<skill-directory>/scripts/validate_board.py" .superlearn/boards/<slug>.json
```

Fix every error and warning it reports (it checks schema, mode/theme values, videoId formats, URL validity, and Mermaid smells). Re-run until clean.

### Export the standalone HTML

After validation passes, bake a self-contained HTML file — the whole app plus the board in one file that opens anywhere with no server:

```bash
python3 "<skill-directory>/scripts/export_html.py" .superlearn/boards/<slug>.json
# → .superlearn/exports/<slug>.html
```

Add `--offline` when the user wants the file to work with no network at all (on a plane, in an air-gapped environment, as a long-term archive). It inlines Mermaid, KaTeX, highlight.js, and the board's figures — a much bigger file, but diagrams, math, highlighting, images, and the JavaScript/HTML runners all work from the file itself. (Python is the one exception: Pyodide fetches its own wasm and stdlib at runtime, so it can't be folded in — the app says so plainly when asked.) Downloads are cached in `.superlearn/vendor/` and reused.

Re-export after any later board edit so the file stays current.
