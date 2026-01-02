#!/bin/bash
# capture-session-id.sh - SessionStart hook to capture Claude session ID
#
# Writes session ID to a known location so workflow commands can read it.
# Input JSON (via stdin):
# {
#   "session_id": "abc123...",
#   "transcript_path": "...",
#   "hook_event_name": "SessionStart",
#   "source": "startup" | "resume" | "clear" | "compact"
# }

set +e

command -v jq >/dev/null 2>&1 || exit 0

INPUT=$(cat)
SESSION_ID=$(echo "$INPUT" | jq -r '.session_id // empty' 2>/dev/null)
[ -z "$SESSION_ID" ] && exit 0

mkdir -p "$HOME/.claude/current" 2>/dev/null

echo "$SESSION_ID" > "$HOME/.claude/current/session-id-$$" 2>/dev/null
echo "$SESSION_ID" > "$HOME/.claude/current/latest" 2>/dev/null

exit 0
