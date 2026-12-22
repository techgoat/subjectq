# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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
