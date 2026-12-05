#!/usr/bin/env python3
"""Write one original one-line joke to /output/entry.txt.

Gate: UTF-8 text, 1 to 280 characters, a single line, not only whitespace.
The joke is written exactly, with no trailing newline.
"""

import os
import sys

JOKE = "My laundromat dryer ate one of my socks, and now the other one waits by the door like he'll come home someday."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = JOKE
    if not (1 <= len(text) <= 280):
        print(f"gate fail: length {len(text)} outside 1..280", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate fail: entry is not a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
