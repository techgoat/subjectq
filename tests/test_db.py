"""Basic tests for database operations."""

import tempfile
from pathlib import Path

import pytest

from subjectq.db import connect, insert_series, get_next_subject
from subjectq.models import Series, Subject
from subjectq.seed import load_seeds


@pytest.fixture
def db():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.db"
        conn = connect(path)
        yield conn
        conn.close()


def test_insert_and_next(db):
    series = Series(name="Test Series", category="test", total_parts=2)
    sid = insert_series(db, series)
    from subjectq.db import insert_subject
    sub = Subject(series_id=sid, part_number=1, title="First", priority="high")
    insert_subject(db, sub)
    next_ = get_next_subject(db)
    assert next_ is not None
    assert next_["title"] == "First"
    assert next_["priority"] == "high"


def test_seed_idempotent(db):
    n1 = load_seeds(db)
    n2 = load_seeds(db)
    assert n1 > 0
    assert n2 == 0
