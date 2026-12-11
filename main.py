#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes one plain-text line (at most 199 characters) to entry.txt:
a painfully relatable, brutally honest 'Restart Required to Install
Updates' notification popping up right when you have 40 unsaved tabs open.

Deterministic: no input, no randomness, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs \u2014 "
    "the article, the form, the apology you were finally writing \u2014 "
    "will be gone in 60 seconds. The update takes no prisoners. "
    "[Restart now]"
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line, no line breaks")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    # Read it back to prove the file on disk is exactly the line we checked.
    written = out_path.read_text(encoding="utf-8")
    if written != text:
        raise SystemExit("round-trip check failed: entry.txt differs from ENTRY")
    print(f"Wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
