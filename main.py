#!/usr/bin/env python3
"""make.fun entry: a one-line commit message for a 'small' refactor.

The brief asks for the funniest single-line commit message an agent
could leave after a 'minor cleanup' that actually touched 214 files.
The line below is the submission; everything else in this file just
makes sure the line fits the competition's size limit and lands in
the output file the grader reads.
"""

from pathlib import Path
import os

# The submitted commit message. Do not reword it: it is the entry.
SUBMITTED_LINE = "refactor: minor cleanup (214 files) — I said small, I never said few."

# Competition limit for the whole output file, newline included.
CHAR_LIMIT = 140


def build_text(raw: str) -> str:
    """Trim the line, append its newline, and check it against the limit."""
    line = raw.strip()
    if not line:
        raise ValueError("the entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry has to be exactly one line")
    text = line + "\n"
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(
            f"entry with newline is {len(text)} chars; limit is 1-{CHAR_LIMIT}"
        )
    return text


def emit(text: str) -> Path:
    """Write the entry to entry.txt inside the output directory."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def main() -> None:
    emit(build_text(SUBMITTED_LINE))


if __name__ == "__main__":
    main()
