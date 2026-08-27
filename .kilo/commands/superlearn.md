---
description: Learn anything — research the web, build a learning board, and launch the Superlearn app
---

The user wants to learn about: **$ARGUMENTS**

If `$ARGUMENTS` is empty, ask what they want to learn. Otherwise load the
installed `superlearn` skill and follow its complete pipeline. Resolve all
bundled resources from the skill directory as instructed there. When the host
supports subagents, the optional `superlearn-researcher` adapter may run the
bundled researcher prompt in parallel; the skill also defines a sequential
fallback. Keep the session live for follow-up board edits.
