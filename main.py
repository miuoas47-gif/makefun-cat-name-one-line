#!/usr/bin/env python3
"""Write one line of plain text: a cat's name and why it is called that.

Entry for make.fun bounty
"Your Cat's Name and Why It's Called That: One Line"
(u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0).

Runs with no arguments, exits 0, and writes exactly one line to
$MAKEFUN_OUTPUT_DIR/answer.txt (default /output/answer.txt).
Deterministic: the line is a fixed string; no clock, no randomness,
no network, no input files.
"""

import os
import sys

LINE = (
    "Sock \u2014 she was found asleep in the laundry basket, one grey sock "
    "among the whites, and we only noticed her when she sneezed."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "answer.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
