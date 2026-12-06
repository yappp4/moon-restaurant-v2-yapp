#!/usr/bin/env python3
"""One-sentence Moon restaurant review (v2b clean-room rebuild).

Writes a single 1-240 character review sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Standard library only, no network, deterministic.

The sentence is 232 characters (234 bytes UTF-8: the em dash U+2014
is 3 bytes), inside the 1-240 gate, verified by running this program
and counting the output file, not by hand.
"""

import os

LINE = (
    "Three stars: the tasting menu was faultless, but in one-sixth gravity "
    "the soup escaped its bowl, my $400 wine hung in the air as a perfect "
    "sphere, and the waiter billed the rescue to my tab \u2014 book the "
    "window seat, and bring a straw."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
