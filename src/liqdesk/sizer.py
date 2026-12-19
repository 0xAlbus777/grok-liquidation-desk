"""SIZER + the math. Paper sizing and the compounding formula.

    python -m liqdesk.sizer --balance 32 --lev 10 --stop 0.4
    python -m liqdesk.sizer --compound 2.1 -0.34 1.8      # moves in %, prints balance path
"""
import argparse
from . import STOP_PCT

def max_loss(balance, lev=10, stop=STOP_PCT):
    return balance * lev * stop / 100

def compound(start, moves, lev=10):
    b, path = start, []
    for m in moves:
        b *= 1 + lev * m / 100
        path.append(round(b, 2))
    return path

def ev(p, avg_win, avg_loss, lev=10):
    """expected % change of balance per trade"""
    return p * avg_win * lev + (1 - p) * avg_loss * lev

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--balance", type=float, default=32)
    ap.add_argument("--lev", type=float, default=10)
    ap.add_argument("--stop", type=float, default=STOP_PCT)
    ap.add_argument("--compound", type=float, nargs="*")
    a = ap.parse_args()
    print(f"max paper loss per trade: ${max_loss(a.balance, a.lev, a.stop):.2f} ({a.lev * a.stop:.1f}% of balance)")
    if a.compound:
        print("balance path:", compound(a.balance, a.compound, a.lev))
