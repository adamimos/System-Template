#!/usr/bin/env python3
"""Create a daily note from Templates/Daily.md."""

import argparse
from datetime import date
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a daily note")
    parser.add_argument("--date", help="Date in YYYY.MM.DD format")
    args = parser.parse_args()

    today = args.date or date.today().strftime("%Y.%m.%d")

    root = Path(__file__).resolve().parents[2]
    template = root / "Templates" / "Daily.md"
    daily_dir = root / "Daily Notes"
    daily_dir.mkdir(parents=True, exist_ok=True)

    target = daily_dir / f"{today}.md"
    if target.exists():
        print(f"Daily note exists: {target}")
        return 0

    content = template.read_text(encoding="utf-8")
    content = content.replace("{{date}}", today)

    target.write_text(content, encoding="utf-8")
    print(f"Created: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
