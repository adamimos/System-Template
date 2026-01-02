---
name: monthly-review
description: Monthly review to bridge weekly and quarterly focus. Use when the user types /monthly or asks for a monthly review.
---

# Monthly Review

1. Determine current quarter and last 4 weeks:
   ```bash
   eval "$(python3 .claude/scripts/quarter_info.py)"
   for i in 7 14 21 28; do date -v -${i}d +%G-W%V; done
   ```
2. Extract focus areas from the quarterly plan.
3. For each of the last 4 weekly notes, extract priorities and Friday reviews.
4. Read `Roles and Values.md` and `Strategic Plan.md` (extract summary sections only).
5. Ask:
   - "What are you proud of?"
   - "What did not get attention?"
   - "Any adjustments for next month?"
6. Write a monthly summary note in `Monthly Reviews/YYYY-MM.md` (create folder if needed).
