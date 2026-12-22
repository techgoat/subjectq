"""Dataclasses representing series and individual subjects.

Follows Arjan Codes guidance: small, focused data structures with type annotations.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal

Priority = Literal["normal", "high"]
SubjectType = Literal["howto", "news", "priority", "other"]

# Allowed destination platforms for urgent/priority subjects.
# Comparison is case-insensitive; stored in canonical form.
VALID_ENDPOINTS: frozenset[str] = frozenset({
    "x",
    "instagram",
    "facebook",
    "tiktok",
    "substack",
    "linkedin",
    "youtube",
    "threads",
    "bluesky",
    "mastodon",
})


def normalize_endpoints(raw: str | None) -> str:
    """Validate and normalize a comma-separated endpoints string.

    Args:
        raw: User input such as "X, Instagram, TikTok" or empty/None.

    Returns:
        Canonical comma-separated string (lowercase, sorted, deduplicated)
        or empty string if none provided.

    Raises:
        ValueError: If any token is not in VALID_ENDPOINTS.
    """
    if not raw or not raw.strip():
        return ""
    tokens = [t.strip().lower() for t in raw.split(",") if t.strip()]
    if not tokens:
        return ""
    invalid = [t for t in tokens if t not in VALID_ENDPOINTS]
    if invalid:
        allowed = ", ".join(sorted(VALID_ENDPOINTS))
        raise ValueError(
            f"Invalid endpoint(s): {', '.join(invalid)}. "
            f"Allowed: {allowed}"
        )
    # Deduplicate and sort for stable storage
    return ",".join(sorted(set(tokens)))


@dataclass
class Series:
    """A named series of related posts (e.g. Python Fundamentals).

    Attributes:
        id: Database primary key (None before insert).
        name: Human-readable series name.
        category: Broad bucket (programming, networking, ai, cybersecurity).
        total_parts: Planned number of posts in the series.
        description: Short summary of the series.
        priority: Base priority for items in this series.
    """

    name: str
    category: str
    total_parts: int
    description: str = ""
    priority: Priority = "normal"
    id: int | None = None


@dataclass
class Subject:
    """A single post subject inside a series.

    Attributes:
        series_id: Foreign key to Series.
        part_number: 1-based position within the series.
        title: Post title or topic.
        subject_type: howto / news / priority / other.
        outline: Optional short outline or key points for the AI.
        links: Optional further-reading URLs (newline-separated or list).
        priority: normal or high (high jumps the queue).
        status: pending / used / skipped.
        notes: Free-form notes or source of a special request.
        endpoints: Comma-separated canonical platform names (validated).
    """

    series_id: int
    part_number: int
    title: str
    subject_type: SubjectType = "howto"
    outline: str = ""
    links: str = ""
    priority: Priority = "normal"
    status: str = "pending"
    notes: str = ""
    endpoints: str = ""
    id: int | None = None
    created: datetime = field(default_factory=datetime.utcnow)
