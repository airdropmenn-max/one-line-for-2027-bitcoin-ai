"""One Line for 2027: Bitcoin and AI — entry writer (stdlib only).

Writes the one-line prediction to entry.txt in MAKEFUN_OUTPUT_DIR
when set, otherwise /output. No trailing newline.
"""

import os
from pathlib import Path

# Spot reference checked 2026-12-12 ~08:26 WIB: BTC about $47,375
# (Finnhub, Binance BTC/USDT). The $80,000 level is roughly +69%
# from spot, so the call can genuinely be wrong by end-2027.
SPOT_USD = 47_375
THRESHOLD_USD = 80_000

ENTRY = (
    "I expect Bitcoin to trade above $80,000 in 2027, but not because "
    "of agents: sats spent on inference may never become treasury "
    "reserves—float, not savings."
)


def main() -> None:
    assert 1 <= len(ENTRY.encode("utf-8")) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert f"${THRESHOLD_USD:,}" in ENTRY
    assert THRESHOLD_USD > SPOT_USD * 1.5  # threshold is not trivial
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
