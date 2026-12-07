#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes one line (at most 140 characters) to /output/entry.txt:
the most convincing lie a developer tells themselves right
before shipping on a Friday -- the one that gets the button
pushed. No code, no data, just the line as it would arrive
in a release-day chat.
"""

import os
import sys

LINE = "I'll ship it Friday; worst case, I'll fix it Monday, and Monday-me is a much better engineer than I am."


def main() -> int:
    if not LINE.strip() or len(LINE) > 140:
        print("entry line fails the 1-140 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read it back: the gate refuses anything over 140 characters,
    # so verify the file on disk is exactly the line we meant.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        print("entry.txt on disk differs from the entry line", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
