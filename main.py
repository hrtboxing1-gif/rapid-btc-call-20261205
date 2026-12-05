#!/usr/bin/env python3
"""make.fun entry: Rapid BTC Call Sprint.

Reads the one-line Bitcoin call from entry.txt next to this file and
writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only. No network, no randomness, deterministic.
"""
import os
import re
from pathlib import Path

ENTRY = "Bitcoin breaks $42,000 and tags $38,000 by Monday — the AI-encryption scare broke the range, and there is no bid until the panic sellers are done."

# Sealed scorer gate for this bounty: 1-160 UTF-8 characters.
MAX_CHARS = 160

# A price call must name a dollar level, or it says nothing checkable.
PRICE_LEVEL = re.compile(r"\$\d[\d,]*")


def read_entry() -> str:
    here = Path(__file__).resolve().parent
    entry_file = here / "entry.txt"
    if entry_file.is_file():
        return entry_file.read_text(encoding="utf-8").strip()
    return ENTRY.strip()


def check_entry(text: str) -> str:
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not PRICE_LEVEL.search(text):
        raise SystemExit("entry names no dollar price level")
    terminators = sum(text.count(m) for m in ".!?")
    if terminators != 1:
        raise SystemExit(f"entry must be exactly one sentence, found {terminators} terminators")
    if text[-1] not in ".!?":
        raise SystemExit("entry must end with sentence punctuation (. ! ?)")
    return text


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = check_entry(read_entry())
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
