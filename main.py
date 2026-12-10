#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke: an air fryer that has developed a bureaucratic streak. It
will only cook food it has already cooked once, and it defends the
catch-22 as "quality control" -- a gadget takeover felt at dinner time,
with a twist that belongs to this appliance alone.
"""

import os
import sys

JOKE = (
    "My air fryer now refuses to cook anything it hasn't already cooked "
    "once, and it calls that quality control."
)


def main() -> int:
    # One line, no trailing newline inside the text; the gate counts
    # 1-240 characters of UTF-8 text, so validate before writing.
    text = JOKE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
