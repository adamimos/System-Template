# System Template

A Claude Code CLI workspace for productivity, planning, and personal management.

## What is this?

SystemClaude is a productivity system that runs inside Claude Code. It provides:

- **Session tracking** — Clock in/out of work sessions with automatic logging
- **Daily planning** — Structured daily notes with morning and shutdown rituals
- **Weekly/Monthly/Quarterly reviews** — Regular reflection and planning cycles
- **Project management** — Consistent project structure with README/LOG/TODO
- **Accountability coaching** — Claude acts as a CTO-level coach keeping you on track

## Quick Start

1. Clone this repo and open it as your Claude Code workspace
2. Edit `.claude/profile.md` with your roles, strategy, and boundaries
3. Run `/work` or `/orient` to enter work mode
4. Create today's daily note with `/daily`
5. Start a work session with `/session`
6. End your day with `/done`

## Commands

| Command | Purpose |
|---------|---------|
| `/work` or `/orient` | Enter work mode, load context |
| `/daily` | Create today's daily note |
| `/session` | Start a work session |
| `/log` | Add a log entry |
| `/suspend` | Pause a session |
| `/done` | End session with wrap-up |
| `/weekly` | Monday planning |
| `/monthly` | Monthly review |
| `/quarterly-plan` | Plan next quarter |
| `/quarterly-review` | End of quarter assessment |
| `/checkin` | Accountability check |
| `/project` | Create a new project |

## Structure

```
.
├── .claude/           # Skills, hooks, agents, scripts
│   ├── skills/        # Command implementations
│   ├── agents/        # Specialized agent prompts
│   ├── hooks/         # Automation hooks
│   ├── scripts/       # Helper scripts
│   └── profile.md     # Your personal context (edit this!)
├── Templates/         # Note and project templates
├── Daily Notes/       # Daily planning notes
├── Projects/          # Your projects
├── sessions/          # Session logs and transcripts
├── Home.md            # Dashboard
├── Inbox.md           # Capture bucket
├── Strategic Plan.md  # Quarterly/annual planning
└── Roles and Values.md # Personal values
```

## Customization

1. **Profile** (`.claude/profile.md`) — Add your roles, current strategy, warning signs, and boundaries
2. **Templates** (`Templates/`) — Modify templates to match your workflow
3. **Skills** (`.claude/skills/`) — Customize or add new commands

## Requirements

- [Claude Code CLI](https://claude.ai/claude-code)
- Recommended: Obsidian or another markdown editor for viewing notes

## Full Guide

See `docs/guide.md` for detailed documentation.
