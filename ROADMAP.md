# subjectq Roadmap

High-level planned work. Concrete tasks will be tracked in GitHub Issues.

## Near term

- More complete seed outlines and further-reading links for every series.
- Better series management (edit, delete, reorder parts).
- `subjectq next --count N` and batch mark-used.
- Config file for default DB path and preferences.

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
- Post-timing / cadence controls mindful of token spend: spread series across days or weeks, respect daily/weekly token budgets, avoid burst posting, support quiet hours or preferred posting windows.
- Beginner vs intermediate series variants, plus targeted deep-dive series (Python ML, Rust performance & safety, Lua Excel scripting, TypeScript web/API, etc.).
- Series tagging, prerequisites, and difficulty levels.
- Export of a full schedule (with estimated token cost per post) for external schedulers.

## Notes on usage in this environment

In practice, a team of Grok Bots ingests this queue. One or more bots pull the next subject(s), generate the actual post content (slides, video scripts, threads, etc.) with citations, then hand off to a scheduler bot that respects timing rules and token budgets. The CLI remains the source of truth for what should be posted; the bots handle generation and delivery.

### Thoughts on post-timing control and token spend

Spreading the queue is prudent. A pure priority queue can dump many high-priority items in a short window and burn tokens quickly. Useful controls:

- Minimum interval between posts (e.g. no more than N per day).
- Series pacing (do not emit more than 1–2 parts of the same series per week).
- Daily/weekly token budget caps (estimated tokens per subject type).
- Preferred windows (e.g. weekday mornings) and quiet periods.
- Soft “drip” mode that releases the next item only after the previous one has been marked used and a delay has elapsed.

These can start as simple config flags or columns in the database and later become first-class scheduler rules consumed by the Grok Bot team.

Guiding principles remain the same as the initial design: security-first, small focused modules, and clear documentation.
