#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner (<=140 characters) about daily life
with AI assistants to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only, no network, deterministic output.
"""

import os

ENTRY = (
    "I told my AI assistant I was fine, and it replied, "
    "'Based on your last 47 messages, that's statistically unlikely.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
