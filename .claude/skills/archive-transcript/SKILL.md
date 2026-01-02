---
name: archive-transcript
description: Generate a rich HTML transcript for the current conversation. Use when the user asks for an HTML transcript.
---

# Archive Transcript

1. Run `date`.
2. Find active session ID if any:
   ```bash
   ls -1 sessions/active/*.md 2>/dev/null | head -1
   ```
3. Find the latest JSONL:
   ```bash
   ls -lt ~/.claude/projects/*/*.jsonl 2>/dev/null | head -1
   ```
4. If a session is active, use its ID. Otherwise use `orphan-<CLAUDE_ID>`.
5. Generate HTML:
   ```bash
   claude-code-transcripts json [JSONL_FILE] -o "sessions/transcripts/html/[SESSION_ID]"
   ```
6. Confirm location and how to open the HTML.
