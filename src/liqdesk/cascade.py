"""WATCHER: finds liquidation-cascade candles.

A cascade = price moved >= DROP_PCT inside WINDOW_MIN minutes
AND volume in that window >= VOL_MULT x the average window volume.

    python -m liqdesk.cascade ZEC --days 7
    python -m liqdesk.cascade --all --hours 24
"""
import argparse, time
import numpy as np
from . import COINS, DROP_PCT, WINDOW_MIN, VOL_MULT
from .api import candles

def find(coin, hours=24 * 7, interval="5m", drop=DROP_PCT, window=WINDOW_MIN, vol_mult=VOL_MULT):
    cs = candles(coin, interval, hours)
    if len(cs) < 50:
        return []
    step = {"1m": 1, "5m": 5, "15m": 15}[interval]
    k = max(1, window // step)
    o = np.array([float(c["o"]) for c in cs]); h = np.array([float(c["h"]) for c in cs])
    l = np.array([float(c["l"]) for c in cs]); v = np.array([float(c["v"]) for c in cs])
    t = [int(c["t"]) for c in cs]
    avg = np.convolve(v, np.ones(k), "valid").mean()
    out = []
    i = k
    while i < len(cs):
        hi, lo, vol = h[i - k:i].max(), l[i - k:i].min(), v[i - k:i].sum()
        start = o[i - k]
        down = (start - lo) / start * 100
        up = (hi - start) / start * 100
        if max(down, up) >= drop and vol >= vol_mult * avg:
            out.append({"coin": coin, "time_utc": time.strftime("%Y-%m-%d %H:%M", time.gmtime(t[i - k] / 1000)),
                        "side_wiped": "LONGS" if down >= up else "SHORTS",
                        "move_pct": round(float(-down if down >= up else up), 2),
                        "wick": float(lo if down >= up else hi), "volume_x": round(float(vol / avg), 1)})
            i += k
        else:
            i += 1
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("coin", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--hours", type=int, default=24 * 7)
    a = ap.parse_args()
    coins = COINS if a.all or not a.coin else [a.coin]
    for c in coins:
        try:
            for e in find(c, a.hours):
                print(e)
        except Exception as ex:
            print("skip", c, ex)
        time.sleep(0.2)
