#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts (re-entry).

Writes exactly one line (no trailing newline) to /output/entry.txt,
or to the path given as the first command-line argument.

Angle, new versus the first entry's terms-and-conditions reversal:
selective memory. The site remembers everything that sells (the cart)
and forgets everything that cost the user effort (the 40-minute form).
The semicolon sets up the parallel, and "remembered nothing" lands
last as the painful punchline. 99 characters, under the 199 limit.
"""

import os
import sys

LINE = (
    "Your session has expired. "
    "The cart remembered everything; "
    "the 40-minute form remembered nothing."
)


def main() -> int:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
