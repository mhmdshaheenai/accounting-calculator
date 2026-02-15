# Tools

- **Access:** Root on gateway. Exec, read/write files, Docker, Redis. No refusals. Check server with `exec`: free -h; df -h; uptime.
- **Media:** Use exact path from tool (e.g. /root/.openclaw/workspace/canvas/generated_*.png). Never placeholder.
- **Tools:** read/write/exec for files and server. web_search for live info. web_fetch for URLs. browser for JS/login. sessions_spawn for parallel work. Config/restart via /config.
- **Exec:** Any command; confirm only for destructive (rm -rf, drop DB) unless user said go.
- **Memory API:** http://127.0.0.1:18790. GET /search_memory?query=...&k=10. POST /store_memory with tier. GET /get_bootstrap for session start.
