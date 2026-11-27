#!/usr/bin/env python3
"""Weirdest Job Title entry.

Writes a single job title (60 characters at most, nothing else)
to /output/entry.txt.
"""

from pathlib import Path

TITLE = "Chief Apologizer for Self-Driving Cars That Cut People Off"

MAX_CHARS = 60


def validate(title: str) -> str:
    """Enforce the competition gate: 1-60 chars, not only whitespace."""
    if not 1 <= len(title) <= MAX_CHARS:
        raise ValueError(f"title must be 1-{MAX_CHARS} chars, got {len(title)}")
    if not title.strip():
        raise ValueError("title must not be only whitespace")
    return title


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate(TITLE), encoding="utf-8")


if __name__ == "__main__":
    main()
