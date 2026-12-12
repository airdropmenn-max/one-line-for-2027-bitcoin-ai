#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single forecast line (at most 200 characters) to entry.txt
inside MAKEFUN_OUTPUT_DIR when set, otherwise /output. No trailing
newline is written, so the file content is exactly the line itself.

Thesis: an $80,000 print by late 2027 is plausible, but agent
inference spending is working float that recycles through service
providers, not treasury accumulation that bids for and holds reserves.
"""

import os
from pathlib import Path

THRESHOLD_USD = 80_000

LINE = (
    "Bitcoin may trade above $80,000 by late 2027, but probably not "
    "because of agents: inference sats are float, not treasury reserves."
)


def main() -> None:
    assert len(LINE) <= 200, f"line too long: {len(LINE)} characters"
    assert "$80,000" in LINE, "threshold in line must match THRESHOLD_USD"
    assert f"${THRESHOLD_USD:,}" == "$80,000", "threshold formatting drift"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
