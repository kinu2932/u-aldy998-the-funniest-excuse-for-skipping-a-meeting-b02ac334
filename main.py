#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting (make.fun).

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
with no trailing newline, and prints it. Python 3.13, standard library only.
"""

import os

EXCUSE = "I can't make it — the meeting room is double-booked with my own surprise birthday party and I wasn't invited."

# The sealed scorer only accepts 1-140 characters of non-whitespace text.
if not 1 <= len(EXCUSE) <= 140 or not EXCUSE.strip():
    raise SystemExit("entry line violates the 1-140 character gate")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)

if __name__ == "__main__":
    main()
