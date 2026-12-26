#!/usr/bin/env python3
"""Write the one line muttered to an alarm clock that will not quit.

The entry is a single half-asleep bargain: nine snooze minutes bought
with a skipped breakfast, a shirt put on in the elevator, and the blame
handed to tomorrow-me. The program writes that line to entry.txt in the
output directory, then reads it back and checks it against the gate
(UTF-8, one line, 1-160 characters, exactly one sentence).
"""

import os
import re
import sys

LINE = (
    "nine more minutes, I'll skip breakfast, dress in the elevator, "
    "and tomorrow-me can be mad at both of us."
)

MAX_CHARS = 160
SENTENCE_END = re.compile(r"[.!?](?:\s|$)")


def output_dir() -> str:
    """Where the grader expects entry.txt; MAKEFUN_OUTPUT_DIR overrides."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check(text: str) -> None:
    """Raise unless text is exactly the one valid line we mean to ship."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    stripped = text.strip()
    if not 1 <= len(stripped) <= MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, gate allows 1-{MAX_CHARS}")
    sentences = len(SENTENCE_END.findall(stripped))
    if sentences != 1:
        raise ValueError(f"entry has {sentences} sentence endings, want exactly 1")
    # Revision: a muttered line should arrive clean — no padding the
    # judge would have to look past, no tabs or control characters
    # sneaking in, and a real full stop where the sentence ends.
    if text != stripped + "\n":
        raise ValueError("entry must be the bare line plus one trailing newline")
    if any(ord(ch) < 0x20 for ch in stripped):
        raise ValueError("entry contains a control character")
    if stripped[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    if stripped != LINE:
        raise ValueError("entry on disk does not match the intended line")


def main() -> int:
    check(LINE + "\n")

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")

    # Clear only the file's previous contents by overwriting it; the
    # output directory itself is the grader's and stays untouched.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    check(written)
    if written != LINE + "\n":
        raise ValueError("read-back bytes differ from what was written")

    print(f"wrote {len(LINE)}-char line to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
