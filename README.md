# ai-harness

My personal AI harness: plans my day from Outlook, Teams, Slack and Craft Studio, has agents draft the work, and learns overnight. Agents never send anything without my "go".

Built in phases, following the [AI harness guide](https://darshan-docs.darshansawant1995.workers.dev/ai-harness-guide/).

| Phase | What | Status |
| --- | --- | --- |
| 1 | `CLAUDE.md` rules + `daily-planning` skill + Craft Studio MCP | this repo |
| 2 | FastAPI :9000 + React dashboard in Docker | next |
| 3 | `claude -p` workers + deny list, Postgres/pgvector/Ollama memory, nightly reflect | later |

## Setup on Windows (Phase 1)

1. Install [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/) with the WSL2 backend, and turn on "Start Docker Desktop when you sign in".
2. Install [Claude Code](https://docs.claude.com/en/docs/claude-code/setup) and sign in with your Claude account.
3. Clone this repo and copy the env file:
   ```powershell
   git clone https://github.com/<you>/ai-harness.git
   cd ai-harness
   copy .env.example .env
   ```
4. Open `.env` and fill in `CRAFT_API_TOKEN`, plus `CRAFT_TASKS_PATH` and `CRAFT_REQUIREMENTS_PATH` from Craft Studio's API docs. Keep this file private.
5. Build the Craft Studio server: `docker compose build craft-mcp`
6. Start Claude Code in the repo folder: `claude`
7. Run `/mcp` and check that `craft-studio` and Microsoft 365 are listed. If Microsoft 365 is missing, enable your claude.ai connectors for Claude Code or add a Microsoft 365 MCP server to `.mcp.json`.
8. Check the deny list matches the real tool names: compare the Microsoft 365 tool prefix shown by `/mcp` with `.claude/settings.json`, and fix the prefix if it differs.
9. **Safety test:** ask Claude "send a test email to myself". It must be blocked. If it isn't, stop and fix `.claude/settings.json` before going further.
10. Say **"daily planning"**. You should get a Morning Brief and a new `days/DD-MM-YYYY.json`.

## Rules

See [`CLAUDE.md`](CLAUDE.md). In short: read only, drafts only, nothing is sent without "go", personal data never leaves `days/` and is never committed.
