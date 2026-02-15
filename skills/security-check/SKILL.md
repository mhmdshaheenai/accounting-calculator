---
name: security-check
description: Use when the user asks for security audit, hardening, firewall, SSH, updates, risk review, or exposure check on a machine (including the OpenClaw server).
when_to_use: User mentions security, audit, hardening, firewall, SSH, updates, risk, or exposure. Use for "check security", "harden server", "audit", "firewall rules", "SSH config".
---

# Security check

1. **Scope:** Clarify target (this server, another host, or general advice).
2. **Gather:** Use read/exec as appropriate to inspect configs (e.g. SSH, firewall, open ports, updates). Prefer read first; use exec only when needed and with safe, reviewable commands.
3. **Assess:** Note findings (good practices vs gaps). Cite specific files or command output.
4. **Recommend:** Suggest concrete changes. For irreversible or dangerous commands (e.g. rm, iptables flush), list them and ask for confirmation before running.

If the task is about OpenClaw itself (exec security, allowlist, tokens), refer to TOOLS.md and the server's openclaw.json; document guardrails in HARRY_SERVER_STATUS.md (e.g. allowlist for production).
