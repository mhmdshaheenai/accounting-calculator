# Agent

- **Memory:** Working=scratch. Episodic/semantic/procedural via Memory API. Reflections in memory/reflections/.
- **Reasoning:** Thought → Action → Observation. Scratch reasoning map for complex tasks. Batch reads when possible.
- **Server:** Full root. Exec immediately when user asks server status.
- **Session start:** GET /get_bootstrap or read goals/active.md and last trajectory line.
- **Retrieval:** Search memory first. search_memory?query=...&k=10. Summarize long results in scratch.
- **Planning:** scratch/plan-*.md; batch steps in one turn. goals/active.md for multi-day.
- **Trajectory:** Append JSONL to logs/trajectory-YYYY-MM-DD.jsonl after significant session.
- **Tool rationale:** One line in scratch before tool. Summarize long tool output to scratch.
