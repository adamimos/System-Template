#!/usr/bin/env python3
"""
Query session files from System.

Reads YAML frontmatter from session files and returns filtered results.
"""

import argparse
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False


def find_root():
    current = Path(__file__).resolve().parent
    while current != current.parent:
        if (current / "sessions").exists() and (current / "Daily Notes").exists():
            return current
        current = current.parent

    default = Path.home() / "Documents" / "System"
    if default.exists():
        return default

    raise FileNotFoundError("Could not find System root directory")


def parse_frontmatter(content: str) -> dict:
    if not content.startswith("---"):
        return {}

    end_match = re.search(r"\n---\s*\n", content[3:])
    if not end_match:
        return {}

    yaml_content = content[3:end_match.start() + 3]

    if HAS_YAML:
        try:
            return yaml.safe_load(yaml_content) or {}
        except yaml.YAMLError:
            return {}
    data = {}
    for line in yaml_content.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def extract_project_name(project_field: str) -> str:
    if not project_field:
        return ""
    match = re.search(r"\[\[([^\]|]+)", str(project_field))
    if match:
        return match.group(1)
    return str(project_field)


def parse_datetime(dt_val) -> datetime | None:
    if not dt_val:
        return None

    if isinstance(dt_val, datetime):
        return dt_val

    formats = [
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(str(dt_val), fmt)
        except ValueError:
            continue
    return None


def get_sessions(root: Path, folder: str = "completed") -> list[dict]:
    sessions_dir = root / "sessions" / folder
    if not sessions_dir.exists():
        return []

    sessions = []
    for file_path in sessions_dir.glob("*.md"):
        if file_path.name.startswith("."):
            continue

        try:
            content = file_path.read_text(encoding="utf-8")
            frontmatter = parse_frontmatter(content)
            if frontmatter:
                frontmatter["_file"] = file_path.name
                frontmatter["_path"] = str(file_path)
                sessions.append(frontmatter)
        except Exception as exc:
            print(f"Warning: Could not read {file_path}: {exc}", file=sys.stderr)

    return sessions


def filter_sessions(sessions: list[dict], project: str | None, days: int | None, status: str | None) -> list[dict]:
    filtered = sessions

    if project:
        project_lower = project.lower()
        filtered = [
            s for s in filtered
            if project_lower in extract_project_name(s.get("project", "")).lower()
        ]

    if days:
        cutoff = datetime.now() - timedelta(days=days)
        filtered = [
            s for s in filtered
            if (dt := parse_datetime(s.get("start", ""))) and dt >= cutoff
        ]

    if status:
        filtered = [
            s for s in filtered
            if s.get("status", "").lower() == status.lower()
        ]

    return filtered


def format_table(sessions: list[dict], fields: list[str]) -> str:
    if not sessions:
        return "No sessions found."

    rows = []
    for s in sessions:
        row = []
        for f in fields:
            val = s.get(f, "")
            if f == "project":
                val = extract_project_name(val)
            elif f in ("start", "end"):
                if dt := parse_datetime(val):
                    val = dt.strftime("%Y-%m-%d %H:%M")
                else:
                    val = str(val)[:16] if val else ""
            else:
                val = str(val)[:50] if val else ""
            row.append(val)
        rows.append(row)

    headers = [f.upper() for f in fields]
    widths = [len(h) for h in headers]
    for row in rows:
        for i, val in enumerate(row):
            widths[i] = max(widths[i], len(val))

    lines = []
    header_line = " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers))
    lines.append(header_line)
    lines.append("-" * len(header_line))

    for row in rows:
        lines.append(" | ".join(val.ljust(widths[i]) for i, val in enumerate(row)))

    return "\n".join(lines)


def format_json(sessions: list[dict], fields: list[str]) -> str:
    output = []
    for s in sessions:
        item = {}
        for f in fields:
            val = s.get(f, "")
            if f == "project":
                val = extract_project_name(val)
            item[f] = val
        output.append(item)
    return json.dumps(output, indent=2, default=str)


def format_brief(sessions: list[dict]) -> str:
    if not sessions:
        return "No sessions found."

    lines = []
    for s in sessions:
        project = extract_project_name(s.get("project", ""))
        task = str(s.get("task", ""))[:40]
        duration = str(s.get("duration", ""))
        start_val = s.get("start", "")
        start = start_val.strftime("%Y-%m-%d") if isinstance(start_val, datetime) else str(start_val)[:10]
        lines.append(f"{start} | {project:20} | {task:40} | {duration}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Query System sessions")
    parser.add_argument("--project", "-p", help="Filter by project name")
    parser.add_argument("--days", "-d", type=int, help="Only sessions from last N days")
    parser.add_argument("--status", "-s", help="Filter by status (active/suspended/done)")
    parser.add_argument("--folder", "-f", default="completed", help="Session folder (active/completed)")
    parser.add_argument("--format", choices=["table", "json", "brief"], default="brief", help="Output format")
    parser.add_argument("--fields", default="start,project,task,duration,summary", help="Comma-separated fields")
    parser.add_argument("--limit", "-n", type=int, default=10, help="Maximum number of results")
    parser.add_argument("--root", help="System root directory")

    args = parser.parse_args()

    try:
        root = Path(args.root) if args.root else find_root()
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    sessions = get_sessions(root, args.folder)
    sessions = filter_sessions(sessions, args.project, args.days, args.status)
    sessions.sort(key=lambda s: s.get("start", ""), reverse=True)
    sessions = sessions[:args.limit]

    fields = [f.strip() for f in args.fields.split(",")]

    if args.format == "json":
        print(format_json(sessions, fields))
    elif args.format == "table":
        print(format_table(sessions, fields))
    else:
        print(format_brief(sessions))


if __name__ == "__main__":
    main()
