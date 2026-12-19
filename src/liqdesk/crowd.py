"""CROWD: which side is crowded right now? Uses funding and open interest
from the public meta endpoint as a proxy (Hyperliquid has no public long/short ratio).

    python -m liqdesk.crowd --top 15
"""
import argparse
from .api import info

def crowd():
    meta, ctx = info({"type": "metaAndAssetCtxs"})
    rows = []
    for u, c in zip(meta["universe"], ctx):
        f = float(c.get("funding") or 0) * 100 * 24 * 365   # annualised %
        oi = float(c.get("openInterest") or 0) * float(c.get("markPx") or 0)
        if oi < 5e6:
            continue
        side = "LONGS crowded" if f > 0 else "SHORTS crowded"
        rows.append((u["name"], round(f, 1), round(oi / 1e6, 1), side))
    return sorted(rows, key=lambda r: -abs(r[1]))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=15)
    for c, f, oi, side in crowd()[: ap.parse_args().top]:
        print(f"{c:8s} funding {f:+7.1f}%/yr  OI ${oi:>8.1f}M  {side}")
