#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — v3 entry.

Writes one exact price call plus one sentence of reasoning to
/output/entry.txt, per the competition spec (gate: 1-240 chars).

Grounding (live data, 2026-12-07 ~04:15 UTC / 12:15 +08):
- CoinGecko: BTC $47,128, +6.95% 24h, 24h high $47,406, low $43,426,
  7d -21.9% (last_updated 2026-12-07T04:14:57Z).
- Coinbase spot: $47,129.92. Kraken last: $47,123.50, 24h high $47,500.
- Call $47,418: a close just above the $47,406 24-hour high — the 6.9%
  daily rebound, itself an 8.5% bounce off the $43,426 low, pushes through
  that level and holds above it into the close.
"""
import os

ENTRY = "$47,418 \u2014 Bitcoin\u2019s 6.9% rebound pushes through the $47,406 24-hour high, closing just above resistance after bouncing 8.5% off the $43,426 low."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
