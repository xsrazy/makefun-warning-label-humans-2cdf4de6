#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes a single-line warning label for the box of a human being to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The gate requires UTF-8 text of 1 to 180 characters, not only
whitespace, in a single plain-text line of at most 25 words, so the
file holds exactly the label bytes and nothing else (no trailing
newline, no notes, no formatting).
"""

import os

os.umask(0o022)

LABEL = "WARNING: This human will ignore this warning, skip the instructions, and blame you when it breaks."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LABEL.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
