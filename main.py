"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only; fully deterministic: no network, no clock,
no randomness, no input. The prediction is a literal string in this file.
"""

import os
import sys

LINE = (
    "By late 2027 Bitcoin likely trades above $75k not because agents "
    "hype it, but because agents probably pay each other their first "
    "$1M bill in sats \u2014 the invoice, not the hype, sets the price."
)


def main() -> int:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line of 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
