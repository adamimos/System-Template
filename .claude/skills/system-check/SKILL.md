---
name: system-check
description: System health check. Use when the user types /system-check or asks to verify system integrity.
---

# System Check

1. Run `date`.
2. Verify today's daily note exists.
3. Verify current weekly note exists.
4. Verify a quarterly plan exists for the current or next quarter.
5. List any active sessions and flag if any are older than 8 hours:
   ```bash
   find sessions/active -name '*.md' -mmin +480 -print
   ```
6. Report findings and suggest next actions.
