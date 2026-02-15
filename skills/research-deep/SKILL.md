---
name: research-deep
description: Use when the user needs deep research, multi-source synthesis, or a report that requires multiple search steps, reading several pages, and comparing/contrasting. Use for "research", "deep dive", "compare", "survey", or "report on X".
when_to_use: User asks for research, deep dive, comparison, survey, or a report requiring multiple sources and synthesis. Prefer this over a single web_search when the task needs multiple hops and structured output.
---

# Research deep

1. **Plan:** Write a short plan in scratch/ (sources to check, questions to answer).
2. **Gather:** Use web_search and web_fetch (and read from workspace/memory if relevant) to collect information. Perform multiple retrieval steps if one source points to another.
3. **Synthesize:** Summarize findings, note agreements and conflicts, cite sources (URL or "from web_search").
4. **Output:** Produce a clear summary or report; use structured sections or bullets. For machine-readable output use a code block or dedicated section.

Optionally use sessions_spawn to run parallel research subagents on different angles and merge their conclusions.
