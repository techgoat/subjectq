"""CLI entry point for subjectq.

Uses argparse. All user input is validated. Logging goes to stderr.
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from subjectq import __version__
from subjectq.db import connect, get_next_subject, insert_series, insert_subject, list_series, mark_used
from subjectq.models import Series, Subject, normalize_endpoints
from subjectq.output import render_series_table, render_subject, to_json, to_markdown
from subjectq.seed import load_seeds

logger = logging.getLogger(__name__)


def setup_logging(verbose: bool) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s", stream=sys.stderr)


def cmd_seed(args: argparse.Namespace) -> None:
    conn = connect()
    n = load_seeds(conn)
    print(f"Seed complete. Newly inserted series: {n}")


def cmd_list(args: argparse.Namespace) -> None:
    conn = connect()
    rows = list_series(conn)
    if args.json:
        print(to_json(rows))
    else:
        render_series_table(rows)


def cmd_next(args: argparse.Namespace) -> None:
    conn = connect()
    sub = get_next_subject(conn)
    if not sub:
        print("Queue empty.")
        return
    if args.json:
        print(to_json(sub))
    else:
        render_subject(sub)
    if args.mark_used:
        mark_used(conn, sub["id"])
        print("(marked used)")


def cmd_add(args: argparse.Namespace) -> None:
    """Add a single subject (creates series if needed for simple cases)."""
    # Validate endpoints early so the user gets a clear error before DB work
    try:
        endpoints = normalize_endpoints(args.endpoints)
    except ValueError as exc:
        logger.error("%s", exc)
        sys.exit(2)

    conn = connect()
    # For prototype: require existing series or create a one-off
    row = conn.execute("SELECT id, total_parts FROM series WHERE name = ?", (args.series,)).fetchone()
    if not row:
        # Create a minimal series
        series = Series(name=args.series, category="custom", total_parts=args.part or 1, description="Added via CLI")
        sid = insert_series(conn, series)
        total = series.total_parts
    else:
        sid = row["id"]
        total = row["total_parts"]

    part = args.part or 1
    subject = Subject(
        series_id=sid,
        part_number=part,
        title=args.title,
        subject_type=args.type,
        priority=args.priority,
        notes=args.notes or "",
        links=args.links or "",
        outline=args.outline or "",
        endpoints=endpoints,
    )
    insert_subject(conn, subject)
    print(f"Added subject to series '{args.series}' (part {part} of {total})")
    if endpoints:
        print(f"  Endpoints: {endpoints}")


def cmd_export(args: argparse.Namespace) -> None:
    conn = connect()
    # Simple: next N pending
    rows = conn.execute(
        """
        SELECT s.*, ser.name AS series_name, ser.total_parts
        FROM subjects s
        JOIN series ser ON ser.id = s.series_id
        WHERE s.status = 'pending'
        ORDER BY CASE s.priority WHEN 'high' THEN 0 ELSE 1 END, ser.id, s.part_number
        LIMIT ?
        """,
        (args.count,),
    ).fetchall()
    data = [dict(r) for r in rows]
    if args.format == "json":
        print(to_json(data))
    else:
        print(to_markdown(data))


def cmd_status(args: argparse.Namespace) -> None:
    conn = connect()
    rows = list_series(conn)
    total_pending = sum(r.get("pending", 0) or 0 for r in rows)
    print(f"Series: {len(rows)}  Pending subjects: {total_pending}")
    if args.json:
        print(to_json(rows))


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="subjectq",
        description="Prioritized subject queue for social-media content series.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    p.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging")
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("seed", help="Load curated seed series (idempotent)").set_defaults(func=cmd_seed)

    sp = sub.add_parser("list", help="List all series")
    sp.add_argument("--json", action="store_true")
    sp.set_defaults(func=cmd_list)

    sp = sub.add_parser("next", help="Show the next subject")
    sp.add_argument("--json", action="store_true")
    sp.add_argument("--mark-used", action="store_true", help="Mark the shown subject as used")
    sp.set_defaults(func=cmd_next)

    sp = sub.add_parser("add", help="Add a subject (high priority for special requests)")
    sp.add_argument("--series", required=True)
    sp.add_argument("--title", required=True)
    sp.add_argument("--type", choices=["howto", "news", "priority", "other"], default="howto")
    sp.add_argument("--priority", choices=["normal", "high"], default="normal")
    sp.add_argument("--part", type=int)
    sp.add_argument("--notes")
    sp.add_argument("--links")
    sp.add_argument("--outline")
    sp.add_argument(
        "--endpoints",
        help="Comma-separated target platforms (e.g. X,Instagram,TikTok). "
             "Allowed: x, instagram, facebook, tiktok, substack, linkedin, youtube, threads, bluesky, mastodon",
    )
    sp.set_defaults(func=cmd_add)

    sp = sub.add_parser("export", help="Export next N subjects")
    sp.add_argument("--format", choices=["json", "md"], default="md")
    sp.add_argument("--count", type=int, default=5)
    sp.set_defaults(func=cmd_export)

    sp = sub.add_parser("status", help="Summary of queue")
    sp.add_argument("--json", action="store_true")
    sp.set_defaults(func=cmd_status)

    return p


def main() -> None:
    """Entry point."""
    parser = build_parser()
    args = parser.parse_args()
    setup_logging(args.verbose)
    try:
        args.func(args)
    except Exception as exc:
        logger.error("%s", exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
