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
- **Endpoint targeting** for urgent or high-priority subjects: allow a subject to specify one or more destination platforms (X, Instagram, Facebook, TikTok, Substack, LinkedIn, YouTube, etc.) so the Grok Bot team can route generation and scheduling accordingly.

## Notes on usage in this environment

In practice, a team of Grok Bots ingests this queue. One or more bots pull the next subject(s), generate the actual post content (slides, video scripts, threads, etc.) with citations, then hand off to a scheduler bot that respects timing rules and token budgets. The CLI remains the source of truth for what should be posted; the bots handle generation and delivery.

### Post-timing and token-spend controls

**Baseline defaults** (adjustable via config):

- Maximum **2 posts per day**
- Maximum **10 posts per week**
- Minimum **6 hours** between posts
- Quiet hours: 22:00–06:00
- Preferred windows: 08:00–11:00 and 14:00–16:00

A real example lives at [`examples/config.toml`](examples/config.toml). Copy it to `~/.config/subjectq/config.toml` (or point `SUBJECTQ_CONFIG` at it). The Grok Bot scheduler (and later the CLI) reads this file for keyword-based overrides.

### Schema sketch for pacing metadata

These columns are **not yet in the live schema**; they are the planned additions when pacing is implemented. They can live on `subjects` (per-item overrides) and/or a new `pacing_state` table.

```sql
-- Optional columns on subjects (or a side table)
ALTER TABLE subjects ADD COLUMN scheduled_at TEXT;          -- ISO timestamp when it should go out
ALTER TABLE subjects ADD COLUMN earliest_at TEXT;           -- do not release before this
ALTER TABLE subjects ADD COLUMN pacing_rule TEXT;           -- which config rule matched
ALTER TABLE subjects ADD COLUMN estimated_tokens INTEGER;   -- rough cost for the scheduler
ALTER TABLE subjects ADD COLUMN tags TEXT;                  -- comma-separated or JSON for keyword matching
ALTER TABLE subjects ADD COLUMN endpoints TEXT;             -- comma-separated or JSON list of target platforms (X, Instagram, TikTok, Substack, …)

-- Lightweight state table the scheduler can update
CREATE TABLE IF NOT EXISTS pacing_state (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    last_post_at TEXT,
    posts_today INTEGER DEFAULT 0,
    posts_this_week INTEGER DEFAULT 0,
    tokens_today INTEGER DEFAULT 0,
    day_key TEXT,          -- YYYY-MM-DD of the counters
    week_key TEXT
);
```

The scheduler bot would:

1. Load `config.toml`
2. Look at pending subjects (priority order)
3. Apply matching rules + current `pacing_state`
4. Decide the next eligible subject and its `scheduled_at`
5. Route generation/scheduling to the platforms listed in `endpoints` (or a sensible default if empty)
6. Update state after a post is marked used

This keeps the core queue simple while giving the bots the metadata they need for granular, token-aware timing and multi-platform delivery.

Guiding principles remain the same as the initial design: security-first, small focused modules, and clear documentation.
