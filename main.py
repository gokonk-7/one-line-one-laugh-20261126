#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Entry for make.fun "One Line, One Laugh"
(u-deysumbrella-one-line-one-laugh-e0cdcda9).

The deliverable is one funny line of text, at most 140 characters. The
line lives in entry.txt next to this file, which is the single source of
truth; this program checks it against the gate (UTF-8, one line, 1-140
characters, not only whitespace) and writes it to /output/entry.txt,
where the judge reads it. The output is fully deterministic: the same
line, byte for byte, on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_FILE = os.path.join(HERE, "entry.txt")
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 140


def load_entry() -> str:
    """Read and validate the entry line from entry.txt."""
    with open(ENTRY_FILE, encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be at most {MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> int:
    text = load_entry()
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and confirm the file holds exactly the validated line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read().strip()
    if written != text:
        raise ValueError("written entry does not match the validated line")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
