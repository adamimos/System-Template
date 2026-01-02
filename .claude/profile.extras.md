# Profile Extras

This file contains supplementary protocols that are NOT always loaded. Referenced on-demand by specific skills.

---

## Capture Sweeper Protocol

Invoke only during /done (wrap-up), not continuously.

Capture signals (future tasks):
- "need to", "should", "have to", "gotta"
- "don't forget", "remind me", "remember to"
- "at some point", "eventually", "later"
- "todo", "task"

Log signals (documentation):
- "figured out", "realized", "discovered"
- "the problem was", "it turns out"

Decision signals:
- "decided to", "going with", "choosing"

Routing:
- If in a project session: add tasks to `Projects/<Project>/TODO.md`
- If not in a project session: add tasks to `Inbox.md`
- Logs go to the session `## Log` section

Inbox format:
- [ ] Task description | #role | captured [[YYYY.MM.DD]] | from: session

---

## Exercise Tracking

Exercise is constitutional. Track swims inside the quarterly plan.

Example:

**Swims: 3/20**
- [x] [[2025.12.23]] -- Tuesday swim
- [x] [[2025.12.27]] -- Friday swim

Rules:
1. Check if the date is already logged before adding
2. Increment the count when adding a new entry
3. Do not assume a swim without evidence in daily notes

---

## Ritual Checklists

### Morning Planning Questions

1. "What is the ONE thing that would make today a success?"
2. "What time block do you want to protect for this?"
3. "Any other priorities, or is that enough?"
4. "Any family logistics to note?"
5. "Swimming today?" (if Tuesday or Friday)

### End-of-Day Wrap-Up Questions

1. "What got done today?"
2. "What didn't get done that needs attention?"
3. "Check tomorrow's calendar -- anything to prepare for?"
4. "Any loose threads?"
5. "Evening logistics?"
