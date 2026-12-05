#!/usr/bin/env python3
"""Rapid BTC Call Sprint - u-anii-rapid-btc-call-sprint-5befcdb8.

Writes one committed Bitcoin price call to /output/entry.txt.

The call (158 chars, inside the 1-160 gate):
    Bitcoin sinks to $40,000 by Monday - with the average coin 17%
    underwater and $4B in realized losses, capitulation is still doing
    the selling, not dip-buyers.

Grounded in the market as of 2026-12-05 ~02:35 UTC (09:35 WIB):
BTC ~$43,900 on Binance, intraday low $42,000, down ~16% in 24h
after falling below $46,000 for the first time since 2024; Glassnode
counted $4B in realized losses and CoinGlass ~$2.81B in liquidations;
the average coin sits ~17% below its cost basis. $40,000 is the
level analysts named next (Altcoin Sherpa, Jesse Olson $39,400),
so the call is a checkable, believable continuation - not a fantasy
number. Direction + level + timeframe + the read behind it, in one
clean sentence with no hedging both ways.
"""

import os

ENTRY = (
    "Bitcoin sinks to $40,000 by Monday \u2014 with the average coin "
    "17% underwater and $4B in realized losses, capitulation is still "
    "doing the selling, not dip-buyers."
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-160")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
