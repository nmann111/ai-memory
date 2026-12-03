# Personal AI Memory Repository

Git-backed personal memory for design style, coding preferences, architecture decisions, and project summaries, indexed with SQLite FTS5 and exposed to Antigravity via MCP (`personal-memory`) and CLI.

## Folder Structure

- `design-style/` — Design system tokens, typography, layout rules, UI patterns, and `references/`
- `preferences/` — Coding style, preferred stacks, and collaboration workflow rules
- `projects/` — Concise 1-page summaries of past projects (`_TEMPLATE.md`)
- `decisions/` — Architecture & design decision records (`_TEMPLATE.md`)
- `chats/` — Distilled takeaways from past chats (`_TEMPLATE.md`, never raw logs)
- `scripts/` — Pure-stdlib Python memory engine (`memory_store.py`), CLI (`memory_cli.py`), MCP server (`memory_mcp.py`), and tests (`test_memory.py`)

## CLI Usage

```bash
python3 /home/nic/ai-memory/scripts/memory_cli.py doctor
python3 /home/nic/ai-memory/scripts/memory_cli.py profile
python3 /home/nic/ai-memory/scripts/memory_cli.py list
python3 /home/nic/ai-memory/scripts/memory_cli.py search "dashboard dark mode"
python3 /home/nic/ai-memory/scripts/memory_cli.py read design-style/DESIGN_SYSTEM.md
```

## MCP Tools (`personal-memory`)

- `memory_get_design_profile`
- `memory_search`
- `memory_list`
- `memory_read`
- `memory_upsert`

## Backing Up to a Private GitHub Remote

```bash
cd /home/nic/ai-memory
git remote add origin git@github.com:<your-user>/ai-memory.git
git push -u origin main
```
