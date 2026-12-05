#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a single short ETH forecast for tomorrow to /output/entry.txt
(the gate: UTF-8 text, 1 to 600 characters, not only whitespace).
"""

import os
import sys

ENTRY = (
    "ETH tomorrow: $1,380. The Dec 5 flush to $1,243 was a liquidation "
    "cascade, not fresh selling: $3.76B of leveraged longs were wiped on "
    "Dec 4, open interest reset and funding flattened, so the forced "
    "sellers are spent while spot buyers defended the December low. With "
    "positioning clean, the path of least resistance is a relief bounce "
    "toward the $1,400 shelf where the breakdown started. Wrong if ETH "
    "closes below $1,243: that reopens the air pocket toward $1,150 and "
    "kills the bounce."
)

MAX_CHARS = 600
MIN_CHARS = 1


def main() -> int:
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        print(
            f"entry is {len(ENTRY)} chars, outside the 1-600 gate",
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "$" not in ENTRY:
        print("entry has no price call", file=sys.stderr)
        return 1
    if len(ENTRY.encode("utf-8")) > 4 * MAX_CHARS:
        print("entry too long in bytes", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Only chmod the file we created, never the output directory itself.
    os.chmod(out_path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
