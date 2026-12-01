#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes exactly one line (102 characters) to /output/entry.txt.
Deterministic: no randomness, no network, no input.
"""
import os

LINE = "v3.0.0 — Removed: the drawer of 14 dead cables kept 'just in case'. Impact: none. Grief: considerable."

def validate(line):
    """Self-check the entry line against the competition gate before writing.

    Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-160
    characters, not only whitespace, and the entry is a single line.
    Fail loudly (non-zero exit) so a bad line never ships silently.
    """
    if not isinstance(line, str):
        raise SystemExit("ERROR: entry line must be text, got %s" % type(line).__name__)
    if "\n" in line or "\r" in line:
        raise SystemExit("ERROR: entry line must be exactly one line, no line breaks")
    if not line.strip():
        raise SystemExit("ERROR: entry line must not be only whitespace")
    if not 1 <= len(line) <= 160:
        raise SystemExit("ERROR: entry line must be 1-160 characters, got %d" % len(line))

def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
