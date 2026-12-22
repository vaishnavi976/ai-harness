---
name: daily-planning
description: Build today's work plan from Outlook, calendar, Teams, Slack and Craft Studio, and write days/DD-MM-YYYY.json plus a Morning Brief. Use when I say "daily planning", "plan my day" or "morning brief".
---

# Daily planning

Goal: one file, `days/DD-MM-YYYY.json` (IST date), that matches `schemas/day.schema.json`, plus a short Morning Brief in chat. Read only. Never send anything.

## Defaults

| Setting | Value |
| --- | --- |
| Timezone | Asia/Kolkata (IST) |
| Working window | 15:00 to 23:00 IST |
| Look-back for mail/chat | since the end of the last working window (23:00 IST yesterday); on Monday, since Friday 15:00 |
| Max tasks in the plan | 12 (the rest go to `later`) |

## Steps

**-1 REMEMBER.** If a memory tool is available, call `recall("daily planning")` and apply the lessons. If yesterday's day file exists, read it: carry over tasks with status `todo` or `in_progress`.

**0 BOARD.** From the `eteam-read` MCP server (read only):
- `task_manager_list_tasks`: my open tasks (status not done). Use `task_manager_list_task_comments` only for tasks with new activity since the look-back.
- `requirement_studio_list_requirements`: requirements added or changed by product owners since the look-back, and `requirement_studio_list_overdue_requirements`.
- Link each task to its requirement where the ids match.
If the eTeam API fails (server down, 401, or 403), fall back in this order, as the guide says (API → email → browser):
1. **Email:** search Outlook since the look-back for notification mails from myeteam.ai / HumanizeIQ (task assigned, status changed, comment, new or updated requirement). Turn each into a task with `source` `task-manager` or `requirement` and the mail as a `ref`.
2. **Browser:** only if a browser tool for my own logged-in Chrome is available, open my Task Manager page on www.myeteam.ai and read the open tasks. Read only: never click buttons that change anything.
Note which path worked in `sources`, e.g. `"eteam": "email-fallback"`, or `"failed"` if none did, and continue.

**1 PULL.** Using the Microsoft 365 tools (and Slack if connected):
- Inbox since look-back, and Sent in the same window (to see what I already answered).
- Calendar events for today's working window.
- Teams chats and channel messages where I'm mentioned or asked something.

**2 JUDGE.**
- Drop noise: newsletters, automated notifications with no ask, FYIs.
- Merge duplicates: the same ask across mail, Teams and Craft Studio becomes one task with several `refs`.
- Mark answered: if Sent or a later chat message already answers it, drop it.

**2b THINK.** For each remaining task, decide `priority` (P1 = blocks someone or due today, P2 = this week, P3 = later), the `nextAction` (one verb phrase), and whether an agent could draft it (`agentCanDraft`). Order tasks by priority, then by meeting times (prep before the meeting).

**3 WRITE.**
- Re-read `days/<today>.json` from disk if it exists. Keep every `notes` field and every task I added by hand. Merge your tasks in by `id`.
- Write the file. Validate it against `schemas/day.schema.json`.
- Task ids: `<source>-<short id>` (for example `task-1234`, `req-56`, `mail-AAMk…` first 12 chars, `teams-…`).

**4 SHOW.** Reply with the Morning Brief:
```
Morning Brief, <weekday DD-MM-YYYY>
Meetings: <n> (first at HH:MM IST)
P1: <n> · P2: <n> · P3: <n>
Top 3:
1. <title> (<source>) → <next action>
...
Sources: mail ok · calendar ok · teams ok · slack skipped · eteam ok
```

**5 CREATE.** Not available yet: `eteam-write` is denied. List the Task Manager changes you'd suggest (new tasks, status updates) in the brief, and I'll do them myself. Do nothing outside `days/`.

## Never

- Send, reply, forward, post, accept/decline, delete or move anything.
- Overwrite `notes`.
- Guess content for a source that failed.
