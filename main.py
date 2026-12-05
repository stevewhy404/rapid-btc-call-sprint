#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one tight line on where Bitcoin goes next.

Deterministic, no network at run time. Writes the entry line to
/output/entry.txt (or $OUTPUT_DIR / $MAKEFUN_OUTPUT_DIR when set).
"""

import os
import sys

# The call: one committed sentence — direction, level, timeframe, and the
# read behind it. Bitcoin has just dropped below $46,000, down 13% in a day
# and 19% in a week.
ENTRY = (
    "Bitcoin reclaims $46,000 within 48 hours: the 13% flush was leveraged "
    "longs capitulating, not holders selling, so the snapback is fast and "
    "the climb slow."
)


def main() -> int:
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
