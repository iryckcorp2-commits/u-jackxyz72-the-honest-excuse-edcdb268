#!/usr/bin/env python3
"""The Honest Excuse: write one honest deadline excuse to entry.txt."""

from pathlib import Path

ENTRY = (
    "Sorry it's late, I spent two days making the spreadsheet beautiful "
    "and only noticed this morning that every number in it was from the "
    "wrong month."
)


def output_path() -> Path:
    """Prefer the harness output directory, fall back to a local one."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def check_gate(text: str) -> None:
    """Gate: one line of UTF-8 text, 1 to 280 characters."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-280")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-empty line")


def main() -> None:
    check_gate(ENTRY)
    path = output_path()
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
