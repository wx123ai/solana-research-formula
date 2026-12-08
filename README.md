# The Daily Solana Research Formula

[![make.fun · the-daily-solana-research-formula](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=solana-research-formula)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/wx123ai/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=solana-research-formula)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/wx123ai/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=solana-research-formula)

A practical AI workflow formula for automating daily Solana market research
and alerting, for the
[make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f):

> DAILY SOL RESEARCH FORMULA, 06:00 UTC cron: 1) PULL CoinGecko/Birdeye prices, Helius RPC tx + active wallets, DexScreener new pairs, Artemis fees/TVL, X/Telegram sentiment. 2) SCORE 24h change, volume z vs 30d, whale moves >$500k (Solscan), GitHub commits. 3) ACT only if 2+ signals agree and SOL moves >3% or token volume z>2.5; else log, skip. 4) ALERT Telegram for HIGH (whale+price), 18:00 UTC email digest for rest; dedupe (token,signal) 6h, max 5/day, quiet 00:00-05:00 UTC. 5) FAIL-SAFE retry 3x backoff, cache last good data, skip missing feed, page on 2nd straight failure; cap cost $2/day.

## Run it

```bash
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` uses only the standard library: no network, no clock, no
randomness. Running it twice gives byte-identical output; the checks
are written up in `TEST.md`.
