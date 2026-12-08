# Candidates — The Daily Solana Research Formula

Gate: entry.txt must be 1–600 UTF-8 chars. Judge criteria in order:
(1) practical ordered workflow, (2) named sources/models/tools + contribution,
(3) daily loop in order, (4) alerting: what/thresholds/routing/dedup,
(5) real-world robustness (rate limits, cost, missing data, retries, fail loud).
Local scores are 1–5 per criterion, judged in that order.

## A — 550 chars — 17
06:00 UTC daily. 1) PULL: CoinGecko SOL price/volume, Helius on-chain txs + new mints, Birdeye DEX volume/liquidity, LunarCrush social volume. 2) SCORE: SOL move >5%/1h=2, volume >3x 7d median=2, whale >$100k=1, new-token liquidity >$50k/1h=1, sentiment swing >20%=1. 3) ACT only at >=4 with 2+ independent signals. 4) ALERT via Telegram: one message, score + evidence links; dedupe by signal hash, 4h cooldown, nightly 22:00 UTC digest. 5) SAFE: 3 retries + backoff, stale-data fallback, $2/day cost cap, any pipeline failure pages Telegram at once.

## B — 583 chars — 20
Daily loop, cron 06:00 UTC. READ CoinGecko (SOL price, 24h volume), Helius (whale transfers, new mints), Birdeye (DEX pairs, liquidity), DexScreener (trending), LunarCrush (social). CHECK in order: price, on-chain, DEX, sentiment. TRIGGER: SOL +/-5%/1h, volume 3x 7d median, whale >$100k, new-pair liquidity >$50k/hr, sentiment +20%. DECIDE: need 2 signals from different sources, else log + wait. ALERT: Telegram, one line per event, dedupe token+signal, 4h silence, digest 22:00 UTC. FAILSAFE: retry x3, backoff 60s, cached snapshot if a feed dies, alert on missed run, cap $2/day.

## C — 588 chars — 20
SOL DESK, 4 runs/day (00/06/12/18 UTC). 1) Fetch CoinGecko SOL + BTC dominance, Helius token transfers, Birdeye top-20 DEX pairs, LunarCrush sentiment. 2) Score 0-3 per signal: price move, volume vs 7d median, whale flow, new liquidity, sentiment. 3) Alert only on total >=5 AND 2 sources agree; single-source spikes go to watchlist. 4) Telegram routing: critical (>=7) pings instantly, rest in 22:00 UTC digest. Dedup: hash(token+signal+day), 6h cooldown. 5) Survive reality: 3 retries, backoff, cached fallback, $2/day cap, heartbeat alert if a run misses, quiet Sundays need +1 signal.

## D — 596 chars — 22
06:00 UTC cron runs research.py. SOURCES: CoinGecko SOL price/volume; Helius whale transfers + mints; Birdeye DEX volume/liquidity; LunarCrush social volume; Alternative.me greed index. ORDER: market, on-chain, DEX, sentiment, then GPT-4o-mini summary (200 tokens max). SIGNALS: SOL +/-5%/1h; volume >3x 7d median; whale >$100k; new-token liquidity >$50k/1h; sentiment >20%. ACTION needs 2 independent signals, else watchlist. ALERTS: Telegram, dedupe (token, signal, 4h), quiet hours except critical. ROBUST: retry 3x/60s, stale-cache fallback, $2/day cap, missing-feed alert, Friday self-grade.

## E — 599 chars — 18
Every day 06:00 UTC: 1) CoinGecko pulls SOL price, volume, market cap. 2) Helius streams whale transfers >$100k and new token mints. 3) Birdeye ranks DEX pairs by 1h volume and liquidity change. 4) LunarCrush measures social-mention velocity. 5) Score: price +/-5%=2, volume 3x median=2, whale=1, new liquidity >$50k=1, sentiment +20%=1; act at >=4 with two independent sources. 6) Telegram alert with score, chart, source links; dedupe hash + 4h cooldown; low scores in 22:00 UTC digest. 7) Guardrails: 3 retries + backoff, cache fallback, $2/day cap, dead-feed page, Sundays need one extra signal.

## F — 597 chars — 21
06:00 UTC, one cron, five checks in order. 1) CoinGecko: SOL price + 24h volume. 2) Helius: whale transfers >$100k, new mints. 3) Birdeye: DEX volume/liquidity, movers. 4) DexScreener: trending pairs. 5) LunarCrush: sentiment velocity. Noise filter: act only when 2+ checks agree: SOL +/-5%/1h, volume >3x 7d median, whale >$100k, new liquidity >$50k/hr, sentiment >20%. Alert: Telegram, HIGH/MED/LOW, dedupe (token+signal) 4h cooldown, digest 22:00 UTC, quiet hours except HIGH. Survival: retry x3 backoff 60s, stale cache fallback, $2/day cap, page if a run fails, Friday review cuts noisy ones.

## G — 595 chars — 23
SOL research loop, 06:00 UTC daily via cron + Python + SQLite. READ: CoinGecko (SOL price/volume), Helius (whale txs, mints), Birdeye (DEX volume/liquidity), LunarCrush (social). SCORE: SOL +/-5%/1h=2, volume 3x 7d median=2, whale >$100k=1, new-token liquidity >$50k/hr=1, sentiment +20%=1. ACT at >=4 AND 2 independent signals; else watchlist. ALERT: Telegram bot, one message with score + links, dedupe token+signal, 4h cooldown, 22:00 UTC digest. FAIL LOUD: 3 retries, 60s backoff, last-good cache, $2/day cap, missed-run page, Friday self-grade prunes noisy signals. Quiet Sunday: +1 signal.

## H — 592 chars — 19
06:00 UTC cron. 1) READ: CoinGecko SOL price/volume, Helius whale transfers + mints, Birdeye DEX volume/liquidity, DexScreener trending, LunarCrush sentiment. 2) SCORE: +/-5% SOL/1h=2, volume 3x 7d median=2, whale >$100k=1, new liquidity >$50k/hr=1, sentiment +20%=1. 3) DECIDE: >=4 points from 2+ independent sources = act; else watchlist. 4) ALERT: Telegram, score + links; dedupe token+signal hash, 4h cooldown, digest 22:00 UTC. 5) SURVIVE: retry x3 + backoff, stale-cache fallback, $2/day cap, page on missed run/dead feed, Friday review drops signals fired twice with no follow-through.

## Verdict
G wins: clearest verb-driven ordered loop (READ/SCORE/ACT/ALERT/FAIL LOUD),
named stack (cron + Python + SQLite) plus four named sources, strongest
robustness (retries, backoff, cache, cost cap, missed-run page, Friday
self-grade, quiet-Sunday rule). G2 improves G by naming the model too:
"last-good cache" -> "cache" and "Friday self-grade" ->
"GPT-4o-mini Friday self-grade", 597 chars. G2 is the submitted entry.
D (model named, five sources) is the runner-up.
