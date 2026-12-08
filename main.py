#!/usr/bin/env python3
"""Write the daily Solana research formula to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a practical AI workflow formula for automating daily Solana
market research and alerting: named sources, ordered checks, real
thresholds, alert routing with dedup, and fail-safe behaviour.
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

ENTRY = (
    "DAILY SOL RESEARCH FORMULA, 06:00 UTC cron: 1) PULL CoinGecko/Birdeye "
    "prices, Helius RPC tx + active wallets, DexScreener new pairs, Artemis "
    "fees/TVL, X/Telegram sentiment. 2) SCORE 24h change, volume z vs 30d, "
    "whale moves >$500k (Solscan), GitHub commits. 3) ACT only if 2+ signals "
    "agree and SOL moves >3% or token volume z>2.5; else log, skip. "
    "4) ALERT Telegram for HIGH (whale+price), 18:00 UTC email digest for "
    "rest; dedupe (token,signal) 6h, max 5/day, quiet 00:00-05:00 UTC. "
    "5) FAIL-SAFE retry 3x backoff, cache last good data, skip missing feed, "
    "page on 2nd straight failure; cap cost $2/day."
)


def main():
    if not 1 <= len(ENTRY) <= 600 or not ENTRY.strip():
        raise SystemExit("entry must be 1-600 characters of non-blank text")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back and verify: a truncated or altered write must fail loudly.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("read-back check failed: entry.txt does not match")
    print(ENTRY)


if __name__ == "__main__":
    main()
