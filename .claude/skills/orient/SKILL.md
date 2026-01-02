---
name: orient
description: HUD for SystemClaude. Use when the user types /orient or /work, asks to start working, or wants a status snapshot before planning or sessions.
---

# Orient (HUD)

1. Run `date` for timestamp.
2. Read `.claude/profile.md` for roles, boundaries, and drift rules.
3. Determine current and next quarter:
   ```bash
   eval "$(python3 .claude/scripts/quarter_info.py)"
   ```
4. Select quarterly plan:
   - Prefer `Quarterly Plans/${CURRENT_Q}.md`
   - Fallback to `Quarterly Plans/${NEXT_Q}.md`
   - If none, list available plans and ask which to use
5. Extract focus areas (do not read the whole file):
   ```bash
   sed -n '/^## Focus Areas/,/^## /p' "$QUARTERLY_PLAN" | head -n -1
   ```
6. Check today's daily note: `Daily Notes/YYYY.MM.DD.md`. If missing, suggest `/daily`.
7. Check current weekly note: `Weekly Notes/$(date +%G-W%V).md`. If Monday and missing, suggest `/weekly`.
8. Check for active session:
   ```bash
   ls -1 sessions/active/*.md 2>/dev/null | head -1
   ```
   If present, extract `task`, `project`, and compute elapsed time from `start`.
9. Time alerts:
   - After 18:45: "Wrap up soon"
   - After 19:00: "Hard cutoff"
10. Output HUD.

Output format:
```
## Heads Up Display

**Date/Time:** [DayName], [Month DD, YYYY] @ [HH:MM AM/PM]
**Quarter:** Q[N] [YYYY]

**Focus Areas (Q[N]):**
1. [Focus area 1]
2. [Focus area 2]
3. [Focus area 3]

**Session:** [Task name] (Xh Xm) | Idle

**Alerts:**
- [Alerts or "None"]
```
