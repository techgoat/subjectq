# Contributing to subjectq

Thank you for considering a contribution.

## Development setup

```bash
git clone https://github.com/techgoat/subjectq.git
cd subjectq
uv sync --extra test --extra docs
uv run subjectq --help
uv run --extra test pytest
```

## Standards

- Follow Arjan Codes principles: small functions, dataclasses for data, type annotations, logging instead of print, SRP.
- Ample docstrings (Google or NumPy style is fine).
- Input validation on all external data.
- Parameterized SQL only.
- Tests for new behavior.
- Update CHANGELOG.md under [Unreleased] before merging.

## Pull requests

1. Fork and create a feature branch.
2. Add tests.
3. Ensure `uv run --extra test pytest` passes.
4. Open a PR with a clear description.

## Reporting issues

Use GitHub Issues. For security issues, email g04t@t3chg04t.wtf instead of opening a public issue.
