---
name: accountability-check
description: Accountability check-in reviewing recent progress. Use when the user types /checkin or asks for a progress review.
---

# Accountability Check

1. Gather data from last 7 daily notes:
   ```bash
   for i in 0 1 2 3 4 5 6; do
     f="Daily Notes/$(date -v -${i}d +%Y.%m.%d).md"
     [ -f "$f" ] && echo "=== $f ===" && grep -E '^\[clock|^- \[.\]' "$f"
   done
   ```
2. Extract this week's priorities from the weekly note.
3. Calculate:
   - Planned vs clocked hours
   - Deep work hours (tagged `#deep`)
   - Role distribution (`#founder`, `#researcher`, `#self`)
   - Morning planning count
   - Shutdown count
4. Check quarterly focus areas for progress.
5. Present a short report and ask for one adjustment.
