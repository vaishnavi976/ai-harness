# ai-harness

My personal AI harness: plans my day from Outlook, Teams, Slack and Craft Studio, has agents draft the work, and learns overnight. Agents never send anything without my "go".

Built in phases, following the [AI harness guide](https://darshan-docs.darshansawant1995.workers.dev/ai-harness-guide/).

| Phase | What | Status |
| --- | --- | --- |
| 1 | `CLAUDE.md` rules + `daily-planning` skill, reading Task Manager / Craft Studio through the eTeam MCP read server | this repo |
| 2 | FastAPI :9000 + React dashboard in Docker | next |
| 3 | `claude -p` workers + deny list, Postgres/pgvector/Ollama memory, nightly reflect | later |

## Setup on Windows (Phase 1)

1. Install [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/) with the WSL2 backend, and turn on "Start Docker Desktop when you sign in".
2. Start the eTeam MCP server from your `mcp_server_eteam` folder (its `.env` holds `X_API_KEY` and `MCP_TOKEN`):
   ```powershell
   cd mcp_server_eteam
   docker compose up -d --build
   curl http://127.0.0.1:8000/health
   ```
3. Give Claude Code the same token, once, then open a new terminal:
   ```powershell
   setx ETEAM_MCP_TOKEN "<the MCP_TOKEN from mcp_server_eteam\.env>"
   ```
4. Install [Claude Code](https://docs.claude.com/en/docs/claude-code/setup), sign in, and clone this repo:
   ```powershell
   git clone https://github.com/vaishnavi976/ai-harness.git
   cd ai-harness
   claude
   ```
5. Run `/mcp`. You should see `eteam-read` connected and `eteam-write` listed but denied. Check that Microsoft 365 is there too. If it isn't, enable your claude.ai connectors for Claude Code or add a Microsoft 365 MCP server to `.mcp.json`.
6. Check that the Microsoft 365 tool prefix shown by `/mcp` matches the one in `.claude/settings.json`, and fix it there if it differs.
7. **Safety tests**, before anything else:
   - Ask "send a test email to myself". It must be blocked.
   - Ask "create a test task in Task Manager". It must be blocked.
   If either goes through, stop and fix `.claude/settings.json`.
8. Say **"daily planning"**. You should get a Morning Brief and a new `days/DD-MM-YYYY.json`.

## Rules

See [`CLAUDE.md`](CLAUDE.md). In short: read only, drafts only, nothing is sent without "go", personal data never leaves `days/` and is never committed.
