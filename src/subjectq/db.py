"""SQLite persistence layer for series and subjects.

All queries are parameterized. Inputs are validated before insertion.
"""

from __future__ import annotations

import logging
import sqlite3
from pathlib import Path
from typing import Any

from subjectq.models import Series, Subject, normalize_endpoints

logger = logging.getLogger(__name__)

DEFAULT_DB = Path.home() / ".config" / "subjectq" / "subjectq.db"


def get_db_path(custom: Path | None = None) -> Path:
    """Return the database path, creating parent directories if needed."""
    path = custom or DEFAULT_DB
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def connect(db_path: Path | None = None) -> sqlite3.Connection:
    """Open (and initialize) the SQLite database.

    Returns:
        A connection with row_factory set to sqlite3.Row.
    """
    path = get_db_path(db_path)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    _ensure_schema(conn)
    return conn


def _ensure_schema(conn: sqlite3.Connection) -> None:
    """Create tables if they do not exist."""
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS series (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            category TEXT NOT NULL,
            total_parts INTEGER NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'normal'
        );

        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            series_id INTEGER NOT NULL REFERENCES series(id) ON DELETE CASCADE,
            part_number INTEGER NOT NULL,
            title TEXT NOT NULL,
            subject_type TEXT DEFAULT 'howto',
            outline TEXT,
            links TEXT,
            priority TEXT DEFAULT 'normal',
            status TEXT DEFAULT 'pending',
            notes TEXT,
            endpoints TEXT DEFAULT '',
            created TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(series_id, part_number)
        );

        CREATE INDEX IF NOT EXISTS idx_subjects_priority_status
            ON subjects(priority DESC, status, series_id, part_number);
        """
    )
    # Lightweight migration for existing DBs that pre-date the endpoints column
    try:
        conn.execute("ALTER TABLE subjects ADD COLUMN endpoints TEXT DEFAULT ''")
        conn.commit()
    except sqlite3.OperationalError:
        # Column already exists
        pass
    conn.commit()


def insert_series(conn: sqlite3.Connection, series: Series) -> int:
    """Insert a series and return its id. Raises on duplicate name."""
    if not series.name or len(series.name) > 200:
        raise ValueError("Series name must be 1-200 characters")
    cur = conn.execute(
        """
        INSERT INTO series (name, category, total_parts, description, priority)
        VALUES (?, ?, ?, ?, ?)
        """,
        (series.name, series.category, series.total_parts, series.description, series.priority),
    )
    conn.commit()
    return int(cur.lastrowid)


def insert_subject(conn: sqlite3.Connection, subject: Subject) -> int:
    """Insert a subject. Validates basic constraints including endpoints."""
    if not subject.title or len(subject.title) > 300:
        raise ValueError("Title must be 1-300 characters")
    if subject.priority not in ("normal", "high"):
        raise ValueError("Priority must be 'normal' or 'high'")
    # Re-validate endpoints (idempotent if already normalized)
    subject.endpoints = normalize_endpoints(subject.endpoints)
    cur = conn.execute(
        """
        INSERT INTO subjects (
            series_id, part_number, title, subject_type, outline, links,
            priority, status, notes, endpoints
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            subject.series_id,
            subject.part_number,
            subject.title,
            subject.subject_type,
            subject.outline,
            subject.links,
            subject.priority,
            subject.status,
            subject.notes,
            subject.endpoints,
        ),
    )
    conn.commit()
    return int(cur.lastrowid)


def get_next_subject(conn: sqlite3.Connection) -> dict[str, Any] | None:
    """Return the next pending subject (high priority first, then series order)."""
    row = conn.execute(
        """
        SELECT s.*, ser.name AS series_name, ser.total_parts, ser.category
        FROM subjects s
        JOIN series ser ON ser.id = s.series_id
        WHERE s.status = 'pending'
        ORDER BY CASE s.priority WHEN 'high' THEN 0 ELSE 1 END,
                 ser.id, s.part_number
        LIMIT 1
        """
    ).fetchone()
    return dict(row) if row else None


def list_series(conn: sqlite3.Connection) -> list[dict[str, Any]]:
    """Return all series with pending/used counts."""
    rows = conn.execute(
        """
        SELECT ser.*,
               COUNT(sub.id) AS total_subjects,
               SUM(CASE WHEN sub.status = 'pending' THEN 1 ELSE 0 END) AS pending
        FROM series ser
        LEFT JOIN subjects sub ON sub.series_id = ser.id
        GROUP BY ser.id
        ORDER BY ser.category, ser.name
        """
    ).fetchall()
    return [dict(r) for r in rows]


def mark_used(conn: sqlite3.Connection, subject_id: int) -> None:
    """Mark a subject as used."""
    conn.execute("UPDATE subjects SET status = 'used' WHERE id = ?", (subject_id,))
    conn.commit()
