#!/bin/bash
# archive-transcript.sh - Claude Code Stop hook for transcript archival
# Receives session info via stdin, generates TEXT transcript (not HTML)
#
# Input JSON (via stdin):
# {
#   "session_id": "abc123...",
#   "transcript_path": "~/.claude/projects/.../session.jsonl",
#   "cwd": "/Users/.../System",
#   "stop_hook_active": false
# }
#
# Output: Appends to sessions/transcripts/text/<SESSION_ID>.md

set +e

command -v jq >/dev/null 2>&1 || exit 0

INPUT=$(cat)
STOP_ACTIVE=$(echo "$INPUT" | jq -r '.stop_hook_active // false' 2>/dev/null)
[ "$STOP_ACTIVE" = "true" ] && exit 0

CLAUDE_SESSION_ID=$(echo "$INPUT" | jq -r '.session_id' 2>/dev/null)
TRANSCRIPT_PATH=$(echo "$INPUT" | jq -r '.transcript_path' 2>/dev/null)
CWD=$(echo "$INPUT" | jq -r '.cwd' 2>/dev/null)

[ -z "$CLAUDE_SESSION_ID" ] && exit 0
[ -z "$TRANSCRIPT_PATH" ] && exit 0
[ -z "$CWD" ] && exit 0

TRANSCRIPT_PATH="${TRANSCRIPT_PATH/#\~/$HOME}"
[ ! -f "$TRANSCRIPT_PATH" ] && exit 0

SYSTEM_SESSION_ID=""
MARKER_FILE="$HOME/.claude/session-env/$CLAUDE_SESSION_ID/.system-session"
if [ -f "$MARKER_FILE" ]; then
    SYSTEM_SESSION_ID=$(cat "$MARKER_FILE" 2>/dev/null | tr -d '[:space:]')
fi

if [ -n "$SYSTEM_SESSION_ID" ]; then
    SESSION_ID="$SYSTEM_SESSION_ID"
else
    SESSION_ID="orphan-${CLAUDE_SESSION_ID:0:24}"
fi

SCRIPT_DIR="$CWD/.claude/scripts"
if [ -x "$SCRIPT_DIR/append-transcript.sh" ]; then
    "$SCRIPT_DIR/append-transcript.sh" "$TRANSCRIPT_PATH" "$SESSION_ID" "$CWD"
fi

exit 0
