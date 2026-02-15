---
name: cache-redis
description: Use when you need to store or retrieve key-value state that should persist across sessions (e.g. last deployment time, feature flags, session hints) or to avoid repeating expensive work (cache key → short result).
when_to_use: User or task requires "remember X for later", "cache", "store state", "last time we did Y", or "check if we already have Z". Server has Redis at 127.0.0.1:6379.
---

# Cache / Redis

- **Store:** Use exec to run `redis-cli -h 127.0.0.1 SET "key" "value"` (or SETEX for TTL). Prefer keys with a prefix e.g. `harry:last_deploy` or `harry:cache:query_hash`.
- **Retrieve:** Use exec to run `redis-cli -h 127.0.0.1 GET "key"`.
- **List keys (optional):** `redis-cli -h 127.0.0.1 KEYS "harry:*"` to see Harry-related keys.
- Keep values short (e.g. one line or small JSON). For large payloads prefer writing to workspace/memory and store only a path or id in Redis.
- If a Redis-backed HTTP or MCP cache service is deployed later, prefer that over raw redis-cli for structured cache lookup.
