#!/bin/bash
# append-transcript.sh - Convert Claude JSONL to markdown and append to transcript
#
# Usage: append-transcript.sh <JSONL_PATH> <SESSION_ID> <CWD>
# Output: Appends to sessions/transcripts/text/<SESSION_ID>.md

set +e

command -v jq >/dev/null 2>&1 || exit 0

JSONL_PATH="$1"
SESSION_ID="$2"
CWD="$3"

[ -z "$JSONL_PATH" ] || [ -z "$SESSION_ID" ] || [ -z "$CWD" ] && exit 0
[ ! -f "$JSONL_PATH" ] && exit 0

TRANSCRIPT_DIR="$CWD/sessions/transcripts/text"
TRANSCRIPT_FILE="$TRANSCRIPT_DIR/$SESSION_ID.md"
LAST_SAVED_FILE="$TRANSCRIPT_DIR/.$SESSION_ID.last-uuid"

mkdir -p "$TRANSCRIPT_DIR" 2>/dev/null || exit 0

LAST_UUID=""
[ -f "$LAST_SAVED_FILE" ] && LAST_UUID=$(cat "$LAST_SAVED_FILE" 2>/dev/null)

PART_NUM=1
if [ -f "$TRANSCRIPT_FILE" ]; then
    PART_NUM=$(grep -c "^## Part " "$TRANSCRIPT_FILE" 2>/dev/null || echo 0)
    PART_NUM=$((PART_NUM + 1))
fi

TASK=""
if [ -f "$CWD/sessions/active/$SESSION_ID.md" ]; then
    TASK=$(grep "^task:" "$CWD/sessions/active/$SESSION_ID.md" 2>/dev/null | sed 's/^task: *"//' | sed 's/"$//')
elif [ -f "$CWD/sessions/completed/$SESSION_ID.md" ]; then
    TASK=$(grep "^task:" "$CWD/sessions/completed/$SESSION_ID.md" 2>/dev/null | sed 's/^task: *"//' | sed 's/"$//')
fi

FOUND_NEW=false
LAST_NEW_UUID=""
CONTENT=""

while IFS= read -r line; do
    TYPE=$(echo "$line" | jq -r '.type // empty' 2>/dev/null)
    UUID=$(echo "$line" | jq -r '.uuid // empty' 2>/dev/null)
    IS_META=$(echo "$line" | jq -r '.isMeta // false' 2>/dev/null)

    [ "$TYPE" != "user" ] && [ "$TYPE" != "assistant" ] && continue
    [ "$IS_META" = "true" ] && continue

    if [ -n "$LAST_UUID" ] && [ "$FOUND_NEW" = "false" ]; then
        if [ "$UUID" = "$LAST_UUID" ]; then
            FOUND_NEW=true
        fi
        continue
    fi

    FOUND_NEW=true
    LAST_NEW_UUID="$UUID"

    if [ "$TYPE" = "user" ]; then
        MSG_CONTENT=$(echo "$line" | jq -r '
            .message.content |
            if type == "string" then .
            elif type == "array" then
                map(select(.type == "text") | .text) | join("\n")
            else empty end
        ' 2>/dev/null)

        [ -z "$MSG_CONTENT" ] && continue
        echo "$MSG_CONTENT" | grep -q "^<command-name>" && continue
        echo "$MSG_CONTENT" | grep -q "^<local-command-stdout>" && continue

        CONTENT="$CONTENT
### User

$MSG_CONTENT
"
    elif [ "$TYPE" = "assistant" ]; then
        MSG_CONTENT=$(echo "$line" | jq -r '
            .message.content |
            if type == "array" then
                map(select(.type == "text") | .text) | join("\n")
            else empty end
        ' 2>/dev/null)

        TOOLS=$(echo "$line" | jq -r '
            .message.content |
            if type == "array" then
                [.[] | select(.type == "tool_use") | .name] | unique | join(", ")
            else empty end
        ' 2>/dev/null)

        [ -z "$MSG_CONTENT" ] && continue

        TOOL_LINE=""
        [ -n "$TOOLS" ] && TOOL_LINE="[Tools: $TOOLS]\n\n"

        CONTENT="$CONTENT
### Assistant

$TOOL_LINE$MSG_CONTENT
"
    fi
done < "$JSONL_PATH"

[ -z "$CONTENT" ] && exit 0

TIMESTAMP=$(date "+%Y-%m-%d %H:%M")

OUTPUT=""
if [ ! -f "$TRANSCRIPT_FILE" ]; then
    OUTPUT="# Session: $SESSION_ID"
    [ -n "$TASK" ] && OUTPUT="$OUTPUT
**Task:** $TASK"
    OUTPUT="$OUTPUT

"
fi

OUTPUT="$OUTPUT---
## Part $PART_NUM -- $TIMESTAMP
$CONTENT"

echo "$OUTPUT" >> "$TRANSCRIPT_FILE"

[ -n "$LAST_NEW_UUID" ] && echo "$LAST_NEW_UUID" > "$LAST_SAVED_FILE"

exit 0
