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

# The contest gate: the entry must be a single line of 1-240 characters.
MIN_LENGTH = 1
MAX_LENGTH = 240


def validate(text: str) -> str:
    """Return the entry text after enforcing the contest gate.

    Strips surrounding whitespace, then requires exactly one line of
    1-240 printable characters: no embedded newlines, no control
    characters (tabs, carriage returns, escape sequences) that would
    break the single-line or UTF-8 checks downstream.
    """
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in cleaned):
        raise ValueError("entry contains a control character")
    if not MIN_LENGTH <= len(cleaned) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(cleaned)} outside "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    return cleaned


def write_entry(text: str, out_dir: str) -> str:
    """Write the validated entry to entry.txt inside out_dir.

    Returns the full output path. A failed directory creation or file
    write is reported with the path that caused it instead of a bare
    traceback, so a bad $MAKEFUN_OUTPUT_DIR is diagnosable at a glance.
    """
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError as exc:
        raise OSError(f"cannot write entry to {out_dir!r}: {exc}") from exc
    return out_path


def main() -> int:
    try:
        text = validate(JOKE)
        out_path = write_entry(text, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
