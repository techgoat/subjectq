"""Curated seed series for core fundamentals.

Each series has a planned total_parts. Individual subjects are representative
outlines that can be refined later. Programming series aim for 10-20 howto
items plus 5-10 news items.

Includes beginner and intermediate variants plus targeted deep-dive series.
"""

from __future__ import annotations

from subjectq.models import Series, Subject

SEED_SERIES: list[tuple[Series, list[Subject]]] = []


def _add(name: str, category: str, total: int, desc: str, items: list[dict]) -> None:
    series = Series(name=name, category=category, total_parts=total, description=desc)
    subjects = [
        Subject(
            series_id=0,  # filled after series insert
            part_number=i + 1,
            title=item["title"],
            subject_type=item.get("type", "howto"),
            outline=item.get("outline", ""),
            links=item.get("links", ""),
            priority=item.get("priority", "normal"),
        )
        for i, item in enumerate(items)
    ]
    SEED_SERIES.append((series, subjects))


# --- Programming Fundamentals (existing core series kept) ---
_add(
    "Python Fundamentals",
    "programming",
    15,
    "Core Python concepts from syntax to packaging, suitable for a 15-part series.",
    [
        {"title": "Python setup with uv and virtual environments", "outline": "Install uv, create project, pyproject.toml basics."},
        {"title": "Variables, types, and f-strings", "outline": "Immutability, type hints introduction."},
        {"title": "Control flow and comprehensions", "outline": "if/for/while, list/dict comprehensions."},
        {"title": "Functions and docstrings", "outline": "Args, kwargs, type annotations, Google-style docstrings."},
        {"title": "Modules, packages, and imports", "outline": "src layout, relative imports."},
        {"title": "Error handling and logging", "outline": "try/except, logging module vs print."},
        {"title": "Dataclasses and enums", "outline": "Prefer dataclasses over plain classes for data."},
        {"title": "Working with files and pathlib", "outline": "Path objects, context managers."},
        {"title": "Testing with pytest", "outline": "Fixtures, parametrize, basic assertions."},
        {"title": "CLI with argparse", "outline": "Subcommands, help text, validation."},
        {"title": "Packaging and distribution", "outline": "hatchling, uv tool install."},
        {"title": "Type checking and mypy (overview)", "outline": "Optional but recommended."},
        {"title": "News: Python 3.14 features and performance", "type": "news", "links": "https://docs.python.org/3/whatsnew/"},
        {"title": "News: uv adoption and Astral tools", "type": "news"},
        {"title": "Further reading roundup", "type": "other", "links": "https://docs.python.org/3/\nhttps://realpython.com"},
    ],
)

_add(
    "Python Beginner",
    "programming",
    8,
    "Gentle introduction to Python for absolute beginners.",
    [
        {"title": "Installing Python and running your first script"},
        {"title": "Variables and basic math"},
        {"title": "Strings and printing"},
        {"title": "If statements"},
        {"title": "For loops"},
        {"title": "Lists"},
        {"title": "Simple functions"},
        {"title": "Further reading for beginners", "type": "other"},
    ],
)

_add(
    "Python Intermediate",
    "programming",
    10,
    "Next steps after fundamentals: more idiomatic and practical Python.",
    [
        {"title": "Generators and iterators"},
        {"title": "Context managers in depth"},
        {"title": "Decorators overview"},
        {"title": "Working with APIs (requests / httpx)"},
        {"title": "Data classes vs Pydantic"},
        {"title": "Logging best practices"},
        {"title": "Packaging a small library"},
        {"title": "News: typing improvements", "type": "news"},
        {"title": "News: packaging tools comparison", "type": "news"},
        {"title": "Further reading", "type": "other"},
    ],
)

_add(
    "Python for Machine Learning",
    "programming",
    12,
    "Targeted series on using Python for ML workflows (without heavy math).",
    [
        {"title": "NumPy basics for data"},
        {"title": "Pandas for tabular data"},
        {"title": "Visualizing with matplotlib / seaborn"},
        {"title": "Scikit-learn pipelines overview"},
        {"title": "Train/test splits and evaluation"},
        {"title": "Feature engineering ideas"},
        {"title": "Saving and loading models"},
        {"title": "Using Hugging Face transformers (intro)"},
        {"title": "News: recent ML library releases", "type": "news"},
        {"title": "News: local ML with smaller models", "type": "news"},
        {"title": "Further reading", "links": "https://scikit-learn.org/stable/"},
        {"title": "Series wrap-up"},
    ],
)

_add(
    "Rust Fundamentals",
    "programming",
    12,
    "Ownership, borrowing, and practical CLI tools in Rust.",
    [
        {"title": "Why Rust and cargo setup"},
        {"title": "Ownership and move semantics"},
        {"title": "Borrowing and references"},
        {"title": "Structs, enums, and pattern matching"},
        {"title": "Error handling with Result"},
        {"title": "Traits and generics overview"},
        {"title": "Collections and iterators"},
        {"title": "Building a simple CLI with clap"},
        {"title": "Testing in Rust"},
        {"title": "News: Recent Rust releases and edition changes", "type": "news"},
        {"title": "News: Popular crates for systems work", "type": "news"},
        {"title": "Further reading", "type": "other", "links": "https://doc.rust-lang.org/book/"},
    ],
)

_add(
    "Rust Beginner",
    "programming",
    8,
    "Gentle entry into Rust for people coming from other languages.",
    [
        {"title": "Installing Rust and cargo"},
        {"title": "Hello world and basic syntax"},
        {"title": "Variables and mutability"},
        {"title": "Functions"},
        {"title": "Ownership explained simply"},
        {"title": "Structs"},
        {"title": "Enums"},
        {"title": "Further reading", "type": "other"},
    ],
)

_add(
    "Rust Performance, Type and Memory Safety",
    "programming",
    10,
    "Targeted series on why Rust is fast and safe.",
    [
        {"title": "Zero-cost abstractions"},
        {"title": "Memory safety without GC"},
        {"title": "Borrow checker in practice"},
        {"title": "Unsafe blocks and when they are needed"},
        {"title": "Profiling Rust code"},
        {"title": "Common performance pitfalls"},
        {"title": "News: recent compiler improvements", "type": "news"},
        {"title": "News: Rust in production systems", "type": "news"},
        {"title": "Further reading", "links": "https://doc.rust-lang.org/nomicon/"},
        {"title": "Series wrap-up"},
    ],
)

_add(
    "Lua Fundamentals",
    "programming",
    10,
    "Lua for configuration, scripting, and embedding (WezTerm, etc.).",
    [
        {"title": "Lua basics and tables"},
        {"title": "Functions and closures"},
        {"title": "Metatables overview"},
        {"title": "Modules and require"},
        {"title": "Embedding and C API concepts"},
        {"title": "WezTerm configuration patterns"},
        {"title": "Error handling in Lua"},
        {"title": "News: Lua 5.4+ features", "type": "news"},
        {"title": "News: Popular Lua projects", "type": "news"},
        {"title": "Further reading", "links": "https://www.lua.org/manual/"},
    ],
)

_add(
    "Lua for Excel Scripting",
    "programming",
    8,
    "Targeted series on using Lua (or Lua-compatible) for Excel automation and scripting.",
    [
        {"title": "Why Lua-style scripting for spreadsheets"},
        {"title": "Basic table and cell access patterns"},
        {"title": "Writing simple formulas in script"},
        {"title": "Looping over ranges"},
        {"title": "Error handling in spreadsheet scripts"},
        {"title": "News: spreadsheet automation tools", "type": "news"},
        {"title": "Further reading"},
        {"title": "Series wrap-up"},
    ],
)

_add(
    "TypeScript Fundamentals",
    "programming",
    12,
    "TypeScript for safer JavaScript, focused on practical typing.",
    [
        {"title": "TS setup with Node/bun and tsconfig"},
        {"title": "Basic types and interfaces"},
        {"title": "Union types and narrowing"},
        {"title": "Generics introduction"},
        {"title": "Classes vs interfaces"},
        {"title": "Modules and imports"},
        {"title": "Working with existing JS"},
        {"title": "Testing with vitest or jest"},
        {"title": "News: TypeScript 5.x features", "type": "news"},
        {"title": "News: Popular TS libraries", "type": "news"},
        {"title": "Strict mode benefits"},
        {"title": "Further reading", "links": "https://www.typescriptlang.org/docs/"},
    ],
)

_add(
    "TypeScript Website and API Examples",
    "programming",
    10,
    "Targeted series showing TypeScript for web front-ends and APIs.",
    [
        {"title": "Setting up a TS + Vite project"},
        {"title": "Typing React components (or vanilla)"},
        {"title": "Fetching data with typed responses"},
        {"title": "Building a simple REST API with Express/Fastify + TS"},
        {"title": "Validation with Zod or similar"},
        {"title": "Error handling patterns"},
        {"title": "News: popular full-stack TS stacks", "type": "news"},
        {"title": "News: type-safe API tools", "type": "news"},
        {"title": "Further reading"},
        {"title": "Series wrap-up"},
    ],
)

_add(
    "Bash Fundamentals",
    "programming",
    10,
    "Practical shell scripting for automation and system tasks.",
    [
        {"title": "Shebang, quoting, and variables"},
        {"title": "Conditionals and loops"},
        {"title": "Functions and return codes"},
        {"title": "Pipes, redirection, and process substitution"},
        {"title": "getopts and argument parsing"},
        {"title": "Error handling (set -euo pipefail)"},
        {"title": "Portable vs bash-specific"},
        {"title": "News: Shellcheck and modern alternatives", "type": "news"},
        {"title": "News: Popular shell tools", "type": "news"},
        {"title": "Further reading", "links": "https://www.gnu.org/software/bash/manual/"},
    ],
)

# --- Other fundamentals ---
_add(
    "Networking Fundamentals",
    "networking",
    12,
    "Core networking concepts for sysadmins and developers.",
    [
        {"title": "OSI model and TCP/IP overview"},
        {"title": "IP addressing and subnets"},
        {"title": "DNS basics"},
        {"title": "HTTP/HTTPS and TLS"},
        {"title": "Firewalls and basic filtering"},
        {"title": "Common ports and services"},
        {"title": "Troubleshooting with ping, traceroute, dig"},
        {"title": "VLANs and segmentation concepts"},
        {"title": "News: Recent protocol or RFC developments", "type": "news"},
        {"title": "News: Common misconfigurations", "type": "news"},
        {"title": "Further reading", "links": "https://www.rfc-editor.org/"},
        {"title": "Series wrap-up"},
    ],
)

_add(
    "AI Fundamentals",
    "ai",
    10,
    "Practical AI concepts without heavy math.",
    [
        {"title": "What is a language model"},
        {"title": "Prompting basics and patterns"},
        {"title": "Local vs cloud inference"},
        {"title": "Embeddings and retrieval concepts"},
        {"title": "Agents and tool use overview"},
        {"title": "Evaluation and hallucination"},
        {"title": "Privacy and local models"},
        {"title": "News: Recent model releases", "type": "news"},
        {"title": "News: Open weights vs closed", "type": "news"},
        {"title": "Further reading", "links": "https://huggingface.co/docs"},
    ],
)

_add(
    "Cybersecurity Fundamentals",
    "cybersecurity",
    12,
    "Practical defensive security concepts.",
    [
        {"title": "Threat modeling basics"},
        {"title": "Least privilege and access control"},
        {"title": "Input validation and injection risks"},
        {"title": "Secrets management"},
        {"title": "Logging and monitoring"},
        {"title": "Updates and patching"},
        {"title": "Network segmentation"},
        {"title": "Phishing and social engineering"},
        {"title": "News: Recent CVEs worth knowing", "type": "news"},
        {"title": "News: Common attack patterns", "type": "news"},
        {"title": "Further reading", "links": "https://owasp.org/"},
        {"title": "Series wrap-up"},
    ],
)


def load_seeds(conn) -> int:
    """Insert all seed series and subjects. Skips series that already exist.

    Returns:
        Number of series newly inserted.
    """
    from subjectq.db import insert_series, insert_subject

    inserted = 0
    for series, subjects in SEED_SERIES:
        try:
            sid = insert_series(conn, series)
            inserted += 1
            for sub in subjects:
                sub.series_id = sid
                insert_subject(conn, sub)
        except Exception:
            # Series already exists — skip
            continue
    return inserted
