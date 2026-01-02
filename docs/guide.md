# System Guide

This guide explains how to use the System workspace with Claude Code CLI. It covers the philosophy, use cases, workflows, and practical commands.

## Philosophy

The system is built around three principles:

1. Rhythm over hustle
   - Daily, weekly, and quarterly rituals are the backbone. The system rewards consistency, not intensity.

2. Evidence over vibes
   - Work is tracked by sessions, clocks, and logs. If it is not captured, it did not happen.

3. Clarity over volume
   - Fewer priorities, tighter focus, and explicit "not this quarter" lists.

Secondary principles:
- Separate capture from processing (capture fast, process on schedule)
- Minimize context load (read small sections, not whole files)
- Keep formats stable (parsing should not break)

## Core Concepts

### Work Mode
- Use `/work` or `/orient` to load a heads-up display (HUD).
- The HUD shows focus areas, session status, and time alerts.

### Notes
- Daily notes: `Daily Notes/YYYY.MM.DD.md`
- Weekly notes: `Weekly Notes/YYYY-Www.md`
- Quarterly plans: `Quarterly Plans/QX YYYY.md`
- Monthly reviews: `Monthly Reviews/YYYY-MM.md`

### Projects
Projects live under `Projects/<Project>/` with three files:
- `README.md` for state and context
- `LOG.md` for session summaries
- `TODO.md` for next actions

### Sessions
A session is a work block tied to a task.
- Active sessions: `sessions/active/`
- Completed sessions: `sessions/completed/`
- Transcripts: `sessions/transcripts/`

No work without a session. If you start working, run `/session`.

## Quick Start (First Day)

1. Open the workspace:
   ```bash
   cd /Users/adamimos/Documents/System
   claude
   ```
2. Run `/work`.
3. If prompted, run `/daily`.
4. Start a session with `/session`.
5. End the day with `/done`.

## Daily Workflow

### Morning (5 minutes)
1. Open today’s daily note.
2. Write 1-3 priorities.
3. Time block the morning.
4. Start your first `/session`.

### During the Day
- Use `/log` for progress and decisions.
- Use `/suspend` if you need to pause and resume later.

### End of Day
- Run `/done` to close the session.
- Finish the shutdown ritual in `Home.md`.

## Weekly Workflow (Monday)

Run `/weekly` and follow the prompts:
- Review quarterly focus areas
- Pull forward items from last week
- Set 3-5 priorities
- Confirm health and home logistics

## Monthly Workflow

Run `/monthly` for a 30-45 minute calibration:
- Review the last 4 weekly notes
- Check focus area progress
- Decide one adjustment for next month

## Quarterly Workflow

### End of Quarter
Run `/quarterly-review`:
- Assess each focus area
- Capture lessons and carry-overs

### Start of Quarter
Run `/quarterly-plan`:
- Define 1-3 focus areas
- Write success criteria
- Name what you are not doing

## Project Workflow

### Create a Project
Use `/project`:
- Creates `README`, `LOG`, and `TODO`
- Adds it to `Projects/Index.md`

### Work on a Project
- Link the task in your daily note to the project (e.g. `-> [[Project]]`).
- Use `/session` to start work.
- Use `/done` to update README, LOG, and TODO automatically.

## Common Use Cases

### Deep Work Block
1. `/daily` if needed
2. Add a time block in Day Plan
3. `/session` with a clear goal
4. `/log` key decisions
5. `/done`

### Management Day
- Short sessions for writing, 1:1 prep, and decisions
- Log decisions with `/log decision: ...`
- Capture follow-ups in project TODOs

### Quick Capture
- If you are mid-session, log tasks in the session log
- If you are not in a session, add tasks to `Inbox.md`

### Research Planning
- `/project` for a new research thread
- Use `README` to capture context and direction
- Use `TODO` to keep the next steps short

### Travel or Low-Capacity Week
- Reduce priorities to 1-2
- Use shorter sessions (30-60 minutes)
- Protect health and family blocks

## Transcripts and Logs

- Text transcripts are appended automatically on stop and during /done or /suspend.
- Use `/archive-transcript` to generate HTML transcripts.
- Session logs remain in `sessions/` and are indexed in project READMEs.

## System Health Check

Run `/system-check` weekly:
- Verify daily/weekly/quarterly files exist
- Flag old active sessions
- Catch drift early

## Invariants (Do Not Break These)

- Keep Day Plan as a checklist, not a table.
- Always use `/session` for work.
- Always close sessions with `/done` or `/suspend`.
- Keep projects inside `Projects/`.

## Troubleshooting

- Daily note missing: run `/daily`.
- Weekly note missing: run `/weekly`.
- Quarterly plan missing: run `/quarterly-plan`.
- Transcript missing: ensure `jq` is installed, then run `/archive-transcript`.

## Command Cheat Sheet

- /work or /orient: status HUD
- /daily: create daily note
- /session: start work block
- /log: add a log entry
- /suspend: pause a session
- /done: close a session
- /weekly: weekly planning
- /monthly: monthly review
- /quarterly-review: close a quarter
- /quarterly-plan: plan a quarter
- /checkin: accountability check
- /project: new project
- /system-check: health check
- /archive-transcript: HTML transcript

