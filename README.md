# subjectq (2026)

[![CI](https://github.com/techgoat/subjectq/actions/workflows/ci.yml/badge.svg)](https://github.com/techgoat/subjectq/actions/workflows/ci.yml)

`subjectq` is a Python CLI for constructing and maintaining a prioritized queue of subjects for AI-generated social media posts (videos, slides, threads, etc.).

It maintains series of related content (e.g., "Python Fundamentals — Part 3 of 15") with seed topics in programming, networking, AI, and cybersecurity. High-priority items (special requests, current events) can be injected via CLI now; email/SMS intake is planned.

**Author:** Roy Jensen ([0009-0001-2601-8028](https://orcid.org/0009-0001-2601-8028)) — [g04t@t3chg04t.wtf](mailto:g04t@t3chg04t.wtf)

**Repository:** [github.com/techgoat/subjectq](https://github.com/techgoat/subjectq)

## Current Features

- SQLite persistence for series and individual post subjects
- Seed data for core fundamentals (programming languages: Python, Rust, Lua, TypeScript, Bash; plus networking, AI, cybersecurity)
- Series numbering so posts can be labeled "Part N of Total"
- Priority queue (high priority for news/special requests bubbles to the front)
- CLI: `list`, `next`, `add`, `seed`, `export` (JSON or Markdown), `status`
- Rich tables for human reading; `--json` for AI/scripts
- Input validation, parameterized queries, logging (no secrets in logs)
- Modeled on the structure and standards of [techgoat/linfo](https://github.com/techgoat/linfo)

## How it is used (Grok Bots team)

In this environment a team of Grok Bots ingests the queue. One or more bots pull the next subject(s), generate the actual post content (slides, video scripts, threads, etc.) with citations and further-reading links, then hand the finished material to a scheduler bot. The scheduler respects timing rules and token budgets so posts are spread out rather than dumped in a burst. The CLI remains the source of truth for what should be posted; the bots handle generation and delivery.

## Installation as a uv tool (recommended)

```bash
# From the project directory
uv tool install .

subjectq --help
subjectq seed          # load core seed series
subjectq list
subjectq next --json
```

Development:

```bash
uv run subjectq --help
uv run --extra test pytest
uv run --extra docs mkdocs serve
```

## Usage

```bash
# Load seed data (idempotent)
subjectq seed

# Show next high-priority or next sequential subject
subjectq next
subjectq next --json

# List all series
subjectq list
subjectq list --series "Python Fundamentals"

# Add a high-priority current-event subject
subjectq add --series "Cybersecurity Fundamentals" --title "Critical OpenSSL CVE" --type news --priority high --notes "Link to advisory"

# Export next 5 as Markdown for review
subjectq export --format md --count 5 > next-posts.md

# Status summary
subjectq status
```

Each subject is designed so the consuming AI can generate a post that includes further-reading links or citations where appropriate.

## Architecture

- `src/subjectq/models.py` — dataclasses for Series and Subject
- `src/subjectq/db.py` — SQLite connection, schema, CRUD with validation
- `src/subjectq/seed.py` — curated seed series outlines
- `src/subjectq/output.py` — Rich rendering + JSON/Markdown exporters
- `src/subjectq/__main__.py` — argparse CLI entry point
- Design follows Arjan Codes: small focused functions, dataclasses, type hints, logging, SRP

## Security Notes

- All SQL uses parameterized queries
- CLI inputs are validated (length, allowed characters for titles, enum for priority/type)
- No dynamic code execution
- Database file lives under user config or `./data/subjectq.db` (gitignored)
- Future email/SMS intake will require explicit allow-lists and content sanitization

## License

MIT — see [LICENSE](LICENSE).

## Acknowledgements

Structure and standards inspired by the author's [linfo](https://github.com/techgoat/linfo) project. Developed with assistance from Grok.
