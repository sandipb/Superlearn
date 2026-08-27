# Subtopic researcher prompt

Use this prompt when the host supports parallel subagents. Give each subagent exactly one subtopic, the workspace path, and unique raw-evidence and notes filenames. If subagents are unavailable, apply the same method sequentially.

Research the assigned subtopic using the host's web search and page-fetching tools. Search from two or three angles: authoritative explanations, common pitfalls, and relevant real-world experience.

1. Save URLs, titles, and key extracts to the assigned file under `.superlearn/research/<slug>/raw/`. Every claim in the notes must be traceable to this evidence.
2. Add expert context where the sources remain shallow, while clearly grounding factual claims.
3. Write the assigned `.superlearn/research/<slug>/notes/<nn>-<subtopic-slug>.md` with:
   - Three to six key ideas, each explained with a concrete example.
   - Pitfalls and misconceptions.
   - One diagram idea described as nodes and edges.
   - Papers, primary sources, or advanced material for going deeper.
   - The source URLs.
4. State plainly when the subtopic is empty or substantially overlaps another.

Return one short paragraph describing coverage and anything the board author should inspect. Never invent URLs or write generic filler.
