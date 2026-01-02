---
name: workflow
description: Work lifecycle for /session, /log, /suspend, and /done. Use whenever the user starts, logs, pauses, or ends work.
---

# Workflow

## Paths
- Active sessions: `sessions/active/`
- Completed sessions: `sessions/completed/`
- Daily notes: `Daily Notes/YYYY.MM.DD.md`
- Projects: `Projects/<Project>/{README.md,LOG.md,TODO.md}`

## Session File Format

```yaml
---
project: "[[Project]]"
task: "Deep work: Task"
goal: "Outcome"
tags: ["deep", "founder"]
daily: "[[YYYY.MM.DD]]"
status: active
start: 2026-01-02T09:15:00
end:
duration:
summary:
---
```

## /session

1. Run `date` and build SESSION_ID: `YYYYMMDD-HHMMSS-XXXX`.
   ```bash
   TS=$(date +%Y%m%d-%H%M%S)
   RAND=$(openssl rand -hex 2)
   SESSION_ID="$TS-$RAND"
   ```
2. Ensure today's daily note exists. If not, suggest `/daily`.
3. Identify the task:
   - If the user gave a task, use it.
   - Otherwise list unchecked Day Plan items and ask which to start.
4. Enforce one active session:
   - If an active session exists, ask to `/suspend` or `/done` it first.
5. Parse project link from task (e.g., `-> [[Project]]`). If missing, ask if this is a project task.
6. If a project is named, verify `Projects/<Project>/` exists. If not, offer `/project`.
7. Create `sessions/active/<SESSION_ID>.md` with frontmatter.
8. Map Claude session ID for transcript routing:
   ```bash
   CLAUDE_SID=$(cat "$HOME/.claude/current/latest" 2>/dev/null)
   if [ -n "$CLAUDE_SID" ]; then
     mkdir -p "$HOME/.claude/session-env/$CLAUDE_SID"
     echo "$SESSION_ID" > "$HOME/.claude/session-env/$CLAUDE_SID/.system-session"
   fi
   ```
9. Update daily note under the selected task:
   ```
   [session:: SESSION_ID]
   [clock-start::YYYY-MM-DDTHH:MM:SS]
   ```
10. Ask for goal if the task is deep work or project-related.
11. Confirm start time and task.

## /log

Routing:
- `/log text` -> session `## Log` + daily `## Work Log`
- `/log decision: ...` -> session `## Decisions`
- `/log note: ...` -> daily `## Notes`

Steps:
1. Run `date` for timestamp.
2. Find active session (warn if none).
3. Append entry with `**HH:MM** -- text`.
4. Confirm: `OK logged`.

## /suspend

1. Run `date`.
2. Find the active session.
3. Ask: "Where are you pausing?"
4. Update session frontmatter: `status: suspended` and add a `## Suspended` note.
5. Close clock in daily note: convert `[clock-start::START]` to `[clock::START--NOW]`.
6. Append transcript chunk:
   ```bash
   CLAUDE_SID=$(cat "$HOME/.claude/current/latest" 2>/dev/null)
   WORKSPACE_SLUG=$(pwd | sed 's/\//-/g')
   JSONL="$HOME/.claude/projects/${WORKSPACE_SLUG}/${CLAUDE_SID}.jsonl"
   bash .claude/scripts/append-transcript.sh "$JSONL" "$SESSION_ID" "$(pwd)"
   ```
7. Confirm with elapsed time.

## /done

1. Run `date`.
2. Find the active session.
3. Close the clock in the daily note.
4. Calculate duration as the sum of all `[clock::START--END]` intervals.
5. Ask wrap-up: Done? Left off? Threads?
6. Update session file: `status: done`, `end`, `duration`, `summary`, and wrap-up.
7. Update daily note: mark task `[x]`, add Work Log summary line.
8. If project-linked:
   - Update `Projects/<Project>/README.md` -> `Where I Left Off`
   - Append entry to `Projects/<Project>/LOG.md`
   - Update `Projects/<Project>/TODO.md`
9. Append transcript chunk (same command as /suspend).
10. Move session file to `sessions/completed/`.
11. Offer log extraction: "Check transcript for missed logs? (y/n)"

## Aliases

- /clockin -> /session
- /clockout -> /done

## Query Sessions

Use the helper script for summaries:
```bash
python3 .claude/scripts/query_sessions.py --days 7 --format table
```
