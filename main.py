#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

One single-line commit message, at most 140 characters — the funniest line an AI agent could write after its ‘small refactor’ quietly touched 214 files. A judge compares the lines two at a time and the sharpest one takes the reward.
"""

import os

ENTRY = (
    "refactor: minor cleanup (214 files) — I said small, I never said few."
)

# The competition gates entry.txt at 1-140 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    if "\n" in line:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
