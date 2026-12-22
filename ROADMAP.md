# subjectq Roadmap

High-level planned work. Concrete tasks will be tracked in GitHub Issues.

## Near term

- More complete seed outlines and further-reading links for every series.
- Better series management (edit, delete, reorder parts).
- `subjectq next --count N` and batch mark-used.
- Config file for default DB path and preferences.
- Basic pacing support: default maximum of 2 posts per day (configurable).

## Intake channels (later)

- IMAP polling for high-priority emails (allow-listed senders only).
- Simple authenticated webhook or local daemon for SMS/text forwarders.
- Registered contributors with API tokens or signed messages.
- Content sanitization and rate limiting for external intake.

## AI integration helpers

- Optional prompt templates that include series context and citation requirements.
- Export formats tailored for specific AI tools or Obsidian.

## Quality

- More comprehensive pytest coverage.
- Pre-commit hooks.
- GitHub Actions CI (already sketched).

## __future__ / possible additions

- GUI or simple browser view of the queue and scheduled topics (e.g. a local web UI or TUI with schedule calendar).
- Visual schedule of upcoming posts with drag-and-drop reordering.
- Integration points for a team of Grok Bots that ingest the queue, generate content, and schedule posts.
- Post-timing / cadence controls mindful of token spend.
- Beginner vs intermediate series variants, plus targeted deep-dive series (Python ML, Rust performance & safety, Lua Excel scripting, TypeScript web/API, etc.).
- Series tagging, prerequisites, and difficulty levels.
- Export of a full schedule (with estimated token cost per post) for external schedulers.

## Notes on usage in this environment

In practice, a team of Grok Bots ingests this queue. One or more bots pull the next subject(s), generate the actual post content (slides, video scripts, threads, etc.) with citations, then hand off to a scheduler bot that respects timing rules and token budgets. The CLI remains the source of truth for what should be posted; the bots handle generation and delivery.

### Post-timing and token-spend controls

**Baseline**: series pacing defaults to a maximum of **two posts per day**. This keeps a steady, sustainable cadence that avoids feed flooding and uncontrolled token burn while still allowing high-priority items to surface quickly.

**Configuration file** for more complex scheduling plans (e.g. `~/.config/subjectq/config.toml` or YAML):

- Global daily/weekly caps
- Per-series overrides
- **Keyword-based granular timings** — rules that match on title, series name, category, type, or tags:
  - `"CVE"` or `priority = high` → allow immediate / same-day
  - `"news"` → prefer morning windows
  - series containing `"Beginner"` → space further apart
  - quiet hours, preferred days, minimum interval between matching items

Example sketch (illustrative only):

```toml
[pacing]
max_per_day = 2
min_interval_hours = 4

[[rules]]
match_keywords = ["CVE", "critical", "advisory"]
max_per_day = 4
prefer_immediate = true

[[rules]]
match_series_contains = ["Beginner"]
max_per_week = 3

[[rules]]
match_type = "news"
prefer_hours = [8, 9, 10]
```

These rules are intended to be read by the Grok Bot scheduler (and optionally enforced or suggested by the CLI when exporting a schedule). Start simple (global max_per_day) and grow the config as needed. Token budget estimates can be layered on later as another rule dimension.

Guiding principles remain the same as the initial design: security-first, small focused modules, and clear documentation.
