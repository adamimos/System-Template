---
name: daily
description: Create today's daily note from Templates/Daily.md when the user types /daily or when the daily note is missing.
---

# Daily Note

1. Run `date` and compute `YYYY.MM.DD`.
2. Check `Daily Notes/YYYY.MM.DD.md`.
3. If missing, run:
   ```bash
   python3 .claude/scripts/new_daily.py
   ```
4. Confirm the path and ask for 1-3 priorities.
