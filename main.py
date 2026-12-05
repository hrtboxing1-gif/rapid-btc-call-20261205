#!/usr/bin/env python3
"""make.fun bounty entry: Rapid BTC Call Sprint.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = 'Bitcoin breaks $42,000 and tags $38,000 by Monday — the AI-encryption scare broke the range, and there is no bid until the panic sellers are done.'

# The sealed scorer requires /output/entry.txt to be 1-160 characters.
MAX_CHARS = 160
MAX_WORDS = 0


def load_entry() -> str:
    """Load the entry text.

    Single source of truth is entry.txt next to this file, so the
    program output and the checked-in entry can never drift apart.
    Falls back to the ENTRY constant only when entry.txt is missing
    (e.g. the file is run standalone without the repo checkout).
    """
    entry_file = Path(__file__).resolve().parent / "entry.txt"
    if entry_file.is_file():
        return entry_file.read_text(encoding="utf-8").strip()
    return ENTRY.strip()


def validate_entry(text: str) -> None:
    """Real checks on the entry before it is written out.

    The gate rejects anything that is not 1-160 characters of
    non-whitespace text, and the judge reads a single sentence, so
    enforce all three here: non-empty, within the limit, one line.
    """
    if not text:
        raise SystemExit("entry is empty")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if MAX_WORDS and len(text.split()) > MAX_WORDS:
        raise SystemExit(f"entry is {len(text.split())} words, over the {MAX_WORDS} limit")
    if text[-1] not in ".!?":
        raise SystemExit("entry must end with sentence punctuation (. ! ?)")


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = load_entry()
    validate_entry(text)
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
