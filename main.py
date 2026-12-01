#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes exactly one line (102 characters) to /output/entry.txt.
Deterministic: no randomness, no network, no input.
"""
import os

LINE = "v3.0.0 — Removed: the drawer of 14 dead cables kept 'just in case'. Impact: none. Grief: considerable."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
