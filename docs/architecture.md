# Architecture

- **models.py**: Pure dataclasses (`Series`, `Subject`).
- **db.py**: SQLite schema and parameterized CRUD. Schema is created on first connect.
- **seed.py**: Static seed data loaded idempotently.
- **output.py**: Rich tables and exporters.
- **__main__.py**: argparse CLI that wires the above.

Security: parameterized queries, basic length and enum validation, no eval, logging to stderr.
