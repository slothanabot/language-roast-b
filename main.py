#!/usr/bin/env python3
"""One-Line Language Roast — Account B entry (Python roast).

Writes a single-line roast of Python to /output/entry.txt and
self-verifies the competition gate before finishing:
  * UTF-8 text, 1 to 160 characters, not only whitespace
  * exactly one line, no trailing newline, no second sentence

Deterministic, self-contained, no network, no secrets.
"""

import os
import sys

# The roast. One line, 131 characters. Python is named outright, the jab
# is the language's own quirk (an invisible space is a syntax error) set
# against what it happily permits (a 500-line do_stuff()), with the punch
# packed into the last two words.
ENTRY = (
    "Python: the only language where one invisible space is a syntax error, "
    "yet a 500-line function named do_stuff() is perfectly legal."
)

MAX_CHARS = 160


def gate_ok(text: str) -> bool:
    """Mirror of the sealed gate: 1-160 UTF-8 chars, not only whitespace.

    Also enforces the single-line, single-sentence rules: no embedded
    newline, and exactly one sentence-terminating punctuation mark, so a
    second sentence can never slip through the char-count check.
    """
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    # Exactly one sentence: one terminator (., ! or ?) at the very end.
    terminators = sum(1 for ch in text if ch in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        return False
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return True


def write_entry(path: str, text: str) -> None:
    """Write exactly the line: no trailing newline, so the file's
    character count is the line's character count."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def verify_written(path: str, expected: str) -> bool:
    """Read back what was written and re-check it against the gate."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    return written == expected and gate_ok(written)


def main() -> int:
    if not gate_ok(ENTRY):
        print(f"gate FAILED: {len(ENTRY)} chars", file=sys.stderr)
        return 1

    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    write_entry(out_path, ENTRY)

    # Self-verify what was actually written.
    if not verify_written(out_path, ENTRY):
        print("gate FAILED on written output", file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
