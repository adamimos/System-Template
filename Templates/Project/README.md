# Project: {{title}}

**Status:** Active
**Last touched:** {{date}}

---

## Where I Left Off



---

## Key Context



---

## TODO

- [ ]

---

## Open Questions



---

## Recent Sessions

```dataview
TABLE start, duration, summary, file.link AS Session
FROM "sessions/completed"
WHERE project = this.file.link
SORT start DESC
LIMIT 10
```
