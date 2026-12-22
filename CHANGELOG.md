# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Expanded seed series: beginner and intermediate variants plus targeted deep-dives (Python for ML, Rust performance/type/memory safety, Lua for Excel scripting, TypeScript website and API examples).
- ROADMAP `__future__` section covering GUI/browser queue views, Grok Bots team workflow, and post-timing controls mindful of token spend.
- README section describing how a team of Grok Bots ingests the queue and schedules posts.
- ROADMAP refined: baseline series pacing of 2 posts per day, plus config-file mechanism for more complex plans with keyword-based granular timings.
- Real example pacing config at `examples/config.toml` (2/day baseline, quiet hours, keyword rules, rough token estimates).
- Schema sketch in ROADMAP for pacing metadata columns (`scheduled_at`, `earliest_at`, `estimated_tokens`, `tags`, plus a `pacing_state` table).
- ROADMAP: urgent/priority subjects can target specific endpoints (X, Instagram, Facebook, TikTok, Substack, etc.); schema sketch includes an `endpoints` column.
- `--endpoints` flag on `subjectq add` with strict validation against an allow-list (x, instagram, facebook, tiktok, substack, linkedin, youtube, threads, bluesky, mastodon). Invalid values raise a clear error. Values are normalized and stored.

## [0.1.0] - 2026-12-22

### Added
- Initial prototype: SQLite-backed subject queue CLI.
- Seed data for core series: Programming Fundamentals (Python, Rust, Lua, TypeScript, Bash), Networking Fundamentals, AI Fundamentals, Cybersecurity Fundamentals.
- CLI commands: list, next, add, seed, export (JSON/Markdown), status.
- Rich output tables + --json support.
- Priority levels (normal/high) for special requests and current events.
- Modular structure following Arjan Codes principles (SRP, dataclasses, type annotations, logging, docstrings).
- Input validation and parameterized SQL for security.
- Basic tests, MkDocs setup, CONTRIBUTING, CODE_OF_CONDUCT, ROADMAP.
