# Superlearn

Superlearn turns "I want to learn X" into a researched, interactive learning
board served at http://localhost:4321. It ships as a Claude Code plugin and as
a standard Agent Skill for OpenAI Codex, Kilo (formerly Kilo Code), and any
agent that reads `SKILL.md`.

## If the user asks to learn, study, or research a topic

Follow the pipeline in `skills/superlearn/SKILL.md` — research first, plan,
iterate until saturated, author and validate the board, serve, keep iterating.
Do not improvise a different flow, and never author a board before research is
saturated.

## Working on this repo

- Zero dependencies by design: every script in `skills/superlearn/scripts/`
  is Python 3.9+ standard library, and the app is one file
  (`skills/superlearn/assets/index.html`) with no build step. Keep it that way.
- `skills/superlearn/` is the canonical, self-contained installable artifact.
  Root-level `scripts/` and `app/` paths are compatibility links for existing
  users; runtime code and assets belong inside the skill.
- Run the tests with `python3 -m unittest discover -s tests -v`.
- The board contract lives in `skills/superlearn/scripts/validate_board.py`;
  if you change it, update `skills/superlearn/references/board-authoring.md`
  (and vice versa) so they never disagree.
- The scrapers must stay polite: identify honestly, tiny request volume, no
  login walls, no paywall or CAPTCHA circumvention — see "The researched data
  isn't ours" in the README.
