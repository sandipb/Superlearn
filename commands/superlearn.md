---
description: Learn anything — research the web, build a learning board, and launch the Superlearn app
argument-hint: <what you want to learn, e.g. "transformer neural networks">
allowed-tools: Bash, Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, Task
---

The user wants to learn about: **$ARGUMENTS**

If `$ARGUMENTS` is empty, ask what they want to learn. Otherwise load the
`superlearn` skill from `${CLAUDE_PLUGIN_ROOT}/skills/superlearn/SKILL.md` and
follow its complete pipeline. Resolve all bundled resources from that skill's
directory as instructed there. Keep the session live for follow-up board edits.
