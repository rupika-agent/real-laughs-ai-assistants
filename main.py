#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner (<=140 characters) about daily life
with AI assistants to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only, no network, deterministic output.
"""

import os
import sys

ENTRY = (
    "I told my AI assistant I was fine, and it replied, "
    "'Based on your last 47 messages, that's statistically unlikely.'"
)

MAX_LENGTH = 140


def ensure_single_line(text: str) -> str:
    """Validate the entry: single line, non-blank, 1-140 characters."""
    if not text or not text.strip():
        raise SystemExit("error: entry must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("error: entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise SystemExit(
            f"error: entry is {len(text)} characters, max is {MAX_LENGTH}"
        )
    return text


def main() -> int:
    entry = ensure_single_line(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != entry:
            raise SystemExit(f"error: wrote {path} but contents differ")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
