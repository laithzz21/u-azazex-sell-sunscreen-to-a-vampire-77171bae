#!/usr/bin/env python3
"""Write the one-line entry for Sell Sunscreen to a Vampire."""

import os
from pathlib import Path

ENTRY = (
    "Vampire, buy sunscreen: 600 years terrorizing kingdoms, and you still "
    "let the sun set you a toddler's bedtime? Brunch, not ashes before the eggs."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def validate(entry: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = entry.lower()
    if "sunscreen" not in lowered:
        raise ValueError("entry must mention sunscreen")
    if "vampire" not in lowered:
        raise ValueError("entry must mention a vampire")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    # Read back and re-validate exactly what landed on disk, so a partial
    # or corrupted write fails loudly instead of reaching the judge.
    written = path.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("written entry does not match the intended entry")


if __name__ == "__main__":
    main()
