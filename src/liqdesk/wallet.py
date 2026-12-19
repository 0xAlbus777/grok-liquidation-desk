"""HUNTER: does a wallet buy liquidation wicks? Scores what share of its opening
size was placed within 30 minutes after a >= 2% move against the trade.

    python -m liqdesk.wallet 0x73045e207623eed9e09f647fec7d3f3c0b4a37a1 --days 7
"""
import argparse, time
from .api import info, candles

def score(user, days=7, move=2.0):
    start = int(time.time() * 1000) - days * 86400_000
    fills = info({"type": "userFillsByTime", "user": user, "startTime": start})
    opens = [f for f in fills if f.get("dir", "").startswith("Open") and ":" not in f["coin"] and not f["coin"].startswith("@")]
    cache, tot, hit = {}, 0.0, 0.0
    for f in opens:
        c = f["coin"]
        if c not in cache:
            cache[c] = [(int(k["t"]), float(k["h"]), float(k["l"])) for k in candles(c, "5m", days * 24 + 1)]
        ks = cache[c]
        i = max(0, sum(1 for k in ks if k[0] <= f["time"]) - 1)
        w = ks[max(0, i - 6): i + 1]
        if not w:
            continue
        px, n = float(f["px"]), float(f["sz"]) * float(f["px"])
        tot += n
        hi, lo = max(k[1] for k in w), min(k[2] for k in w)
        against = (hi - px) / hi * 100 if f["dir"] == "Open Long" else (px - lo) / lo * 100
        if against >= move:
            hit += n
    return {"user": user, "opens": len(opens), "notional": round(tot), "wick_share_pct": round(100 * hit / tot, 1) if tot else 0}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("user")
    ap.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    print(score(a.user, a.days))
