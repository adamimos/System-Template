#!/usr/bin/env python3
"""
Context Threshold Hook for Claude Code
Triggers warning when context usage exceeds threshold (default 90%).

Hook type: UserPromptSubmit
Purpose: Warn Claude to wrap up and run /done when context is nearly full.
"""

import json
import sys
from pathlib import Path

CONTEXT_WINDOW_TOKENS = 200000
THRESHOLD_PERCENT = 90
CHARS_PER_TOKEN = 4


def get_transcript_size(transcript_path: str) -> int:
    path = Path(transcript_path)
    if not path.exists():
        return 0

    total_chars = 0
    try:
        with open(path, "r") as handle:
            for line in handle:
                if line.strip():
                    total_chars += len(line)
    except Exception:
        return 0

    return total_chars // CHARS_PER_TOKEN


def main() -> int:
    try:
        hook_input = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0

    transcript_path = hook_input.get("transcript_path", "")
    if not transcript_path:
        return 0

    current_tokens = get_transcript_size(transcript_path)
    threshold_tokens = int(CONTEXT_WINDOW_TOKENS * THRESHOLD_PERCENT / 100)
    usage_percent = int(current_tokens / CONTEXT_WINDOW_TOKENS * 100)

    if current_tokens >= threshold_tokens:
        warning = f"""## CONTEXT THRESHOLD WARNING

Context usage: {usage_percent}% ({current_tokens:,} / {CONTEXT_WINDOW_TOKENS:,} tokens)

Action required:
1. Complete the current task concisely
2. Update logs
3. Run /done or end the session

Do not start new tasks. Wrap up now."""
        print(warning)
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
