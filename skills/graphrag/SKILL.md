---
name: graphrag
description: Use when the user asks broad, thematic, or relational questions over past context—e.g. "what are the main themes?", "how does X relate to Y?", "summarize what we've discussed about Z."
when_to_use: Global sensemaking, multi-hop reasoning over memory, or questions that connect disparate information. Prefer over plain search_memory when the question is about themes, relationships, or high-level summary.
---

# GraphRAG

1. **Call Memory API:** `GET http://127.0.0.1:18790/graphrag_query?question=<user question>` (e.g. via web_fetch). This returns community summaries and an optional local subgraph.
2. **Use the summaries** as context for your answer. Community summaries capture themes and relations across entities in memory.
3. **If the response is empty or thin,** fall back to `search_memory?query=...&mode=hybrid` and synthesize from retrieved snippets.
4. **Answer** by synthesizing the GraphRAG output with any other context; cite "from GraphRAG community summaries" when relevant.

For narrow factual lookups, use search_memory (hybrid or vector) instead. Use GraphRAG for "what are the main themes?", "how does X relate to Y?", or "summarize everything about Z."
