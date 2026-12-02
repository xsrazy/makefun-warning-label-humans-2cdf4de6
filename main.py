#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes a single-line warning label for the box of a human being to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The gate requires UTF-8 text of 1 to 180 characters, not only
whitespace, in a single plain-text line of at most 25 words, so the
file holds exactly the label bytes and nothing else (no trailing
newline, no notes, no formatting).

The label turns the warning on itself: its honest warning is that a
human will ignore the warning, skip the instructions, and blame
someone else when things break. Seven candidates were written and
judged head-to-head against the competition's judge criteria (see
CANDIDATES.md); this one won for being the most universal truth, the
clearest warning-label register, and the most quotable surprise.
"""

import os

os.umask(0o022)

WARNING_LABEL = "WARNING: This human will ignore this warning, skip the instructions, and blame you when it breaks."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(WARNING_LABEL.encode("utf-8"))
    # Permissions are set on the output file only; the output
    # directory itself is never chmodded.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
