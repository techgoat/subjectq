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

Guiding principles remain the same as the initial design: security-first, small focused modules, and clear documentation.
