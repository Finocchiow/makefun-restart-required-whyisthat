#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes the single-line honest popup (exactly 140 characters, one line, no
trailing newline) to output/entry.txt (or $OUTPUT_DIR/entry.txt).

The popup is honest because it prices both choices: restarting now costs
the invoice due in 20 minutes, and snoozing costs the same ten minutes
for the fifteenth time. No fake urgency, no "later" that never comes —
just the real trade-off, in one line.
"""

import os
import sys

POPUP = (
    "Restart required. [Restart now: miss the invoice due in 20 minutes "
    "\u2014 the restart takes 23] [Remind me in 10 minutes, like the last "
    "14 times]"
)


def main() -> int:
    # The bounty rule: one plain-text line, max 199 characters.
    assert len(POPUP) == 140, f"popup is {len(POPUP)} chars, expected 140"
    assert "\n" not in POPUP, "popup must be a single line"

    out_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(POPUP)
    print(f"wrote {path} ({len(POPUP)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
