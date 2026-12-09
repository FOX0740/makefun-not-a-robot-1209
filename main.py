#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one original sentence proving its writer is a human (not an AI agent
passing a test) to /output/entry.txt.

Python 3.13 standard library only.
"""

import os
import sys

ENTRY = "I have argued with my GPS for twenty minutes, lost, and still blamed the road."

# Gate (per RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 250
# characters, not only whitespace; the line itself must be a single sentence
# of at most 25 words.
MAX_CHARS = 250
MAX_WORDS = 25


def main() -> int:
    os.umask(0o022)
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS} chars")
    if ENTRY.strip() == "":
        raise SystemExit("entry is only whitespace")
    words = ENTRY.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"entry has {len(words)} words, over the {MAX_WORDS}-word limit")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be a single sentence")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    # Read-back verification: re-read the file and assert it matches the
    # entry exactly and still satisfies the gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        back = fh.read()
    assert back == ENTRY, "read-back mismatch"
    assert 1 <= len(back) <= MAX_CHARS and back.strip(), "read-back fails gate"
    assert len(back.split()) <= MAX_WORDS, "read-back over word limit"
    # Byte-level verification: the file on disk must be exactly the entry
    # encoded as UTF-8, a single line with no trailing newline or extra bytes.
    with open("/output/entry.txt", "rb") as fh:
        raw = fh.read()
    assert raw == ENTRY.encode("utf-8"), "byte-level read-back mismatch"
    assert b"\n" not in raw and b"\r" not in raw, "entry must be a single line"
    assert len(raw) == os.path.getsize("/output/entry.txt"), "size mismatch"
    print(back)
    return 0


if __name__ == "__main__":
    sys.exit(main())
