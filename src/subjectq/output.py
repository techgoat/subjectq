"""Output formatting: Rich tables, JSON, and Markdown export."""

from __future__ import annotations

import json
from typing import Any

from rich.console import Console
from rich.table import Table

console = Console()


def render_series_table(rows: list[dict[str, Any]]) -> None:
    """Print a Rich table of series."""
    table = Table(title="Subject Series")
    table.add_column("ID", justify="right")
    table.add_column("Name")
    table.add_column("Category")
    table.add_column("Parts")
    table.add_column("Pending")
    for r in rows:
        table.add_row(
            str(r["id"]),
            r["name"],
            r["category"],
            str(r["total_parts"]),
            str(r.get("pending", 0)),
        )
    console.print(table)


def render_subject(subject: dict[str, Any]) -> None:
    """Pretty-print a single subject with series context."""
    console.print(f"[bold]Next subject[/bold]")
    console.print(f"Series: {subject['series_name']} (Part {subject['part_number']} of {subject['total_parts']})")
    console.print(f"Title: {subject['title']}")
    console.print(f"Type: {subject['subject_type']}  Priority: {subject['priority']}")
    if subject.get("endpoints"):
        console.print(f"Endpoints: {subject['endpoints']}")
    if subject.get("outline"):
        console.print(f"Outline: {subject['outline']}")
    if subject.get("links"):
        console.print(f"Links:\n{subject['links']}")
    if subject.get("notes"):
        console.print(f"Notes: {subject['notes']}")


def to_json(data: Any) -> str:
    """Serialize to indented JSON."""
    return json.dumps(data, indent=2, default=str)


def to_markdown(subjects: list[dict[str, Any]]) -> str:
    """Render a list of subjects as Markdown."""
    lines = ["# Next Subjects\n"]
    for s in subjects:
        lines.append(f"## {s['series_name']} — Part {s['part_number']} of {s['total_parts']}")
        lines.append(f"**{s['title']}**  \n")
        lines.append(f"*Type:* {s['subject_type']} | *Priority:* {s['priority']}\n")
        if s.get("endpoints"):
            lines.append(f"*Endpoints:* {s['endpoints']}\n")
        if s.get("outline"):
            lines.append(f"{s['outline']}\n")
        if s.get("links"):
            lines.append("**Further reading:**")
            for link in s["links"].splitlines():
                if link.strip():
                    lines.append(f"- {link.strip()}")
            lines.append("")
        lines.append("---\n")
    return "\n".join(lines)
