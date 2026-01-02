---
name: weekly-planning
description: Weekly planning for Monday mornings. Use when the user types /weekly or asks to plan the week.
---

# Weekly Planning

1. Determine current quarter and weekly note path:
   ```bash
   eval "$(python3 .claude/scripts/quarter_info.py)"
   WEEK_FILE="Weekly Notes/$(date +%G-W%V).md"
   PREV_WEEK="Weekly Notes/$(date -v -7d +%G-W%V).md"
   ```
2. Read quarterly focus areas (extract only the section).
3. Read `Roles and Values.md` (small file).
4. Read last week's Friday Review (if exists).
5. Process Inbox and project TODOs:
   ```bash
   sed -n '/^## Unprocessed/,/^## /p' Inbox.md | head -n -1
   for f in Projects/*/TODO.md; do
     echo "=== $f ===" && sed -n '/^## In Progress/,/^## Completed/p' "$f" | head -n -1
   done
   ```
6. Ask for 3-5 priorities (one at a time). Keep it tight.
7. Ask calendar reality, health (swims), and home logistics.
8. Create or update the weekly note using `Templates/Weekly.md` structure.
9. Confirm priorities and send-off message.
