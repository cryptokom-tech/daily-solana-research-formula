"""The Daily Solana Research Formula — make.fun entry.

Writes the winning formula (candidate G2, 597 chars, judged best of 8
local candidates) to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, no
network, deterministic.
"""

import os

LINE = (
    "SOL research loop, 06:00 UTC daily via cron + Python + SQLite. "
    "READ: CoinGecko (SOL price/volume), Helius (whale txs, mints), "
    "Birdeye (DEX volume/liquidity), LunarCrush (social). "
    "SCORE: SOL +/-5%/1h=2, volume 3x 7d median=2, whale >$100k=1, "
    "new-token liquidity >$50k/hr=1, sentiment +20%=1. "
    "ACT at >=4 AND 2 independent signals; else watchlist. "
    "ALERT: Telegram bot, one message with score + links, dedupe token+signal, "
    "4h cooldown, 22:00 UTC digest. "
    "FAIL LOUD: 3 retries, 60s backoff, cache, $2/day cap, missed-run page, "
    "GPT-4o-mini Friday self-grade prunes noisy signals. "
    "Quiet Sunday: +1 signal."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the line and pass the 1-600 char gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt differs from LINE"
    assert 1 <= len(written) <= 600 and written.strip(), "gate failed"
    assert len(written.encode("utf-8")) <= 600, "gate failed (bytes)"


if __name__ == "__main__":
    main()
