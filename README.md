# Grok Liquidation Desk

An 8-bot desk for Grok Bot that waits for liquidation cascades and trades the wick, packaged as agent instructions plus small read-only Python tools.

The rule: never chase. Only act when a coin moved ≥ 5% in 15 minutes on ≥ 10× normal volume (the crowd is being liquidated), then enter at the wick after the first reversal candle with a 0.4% stop.

> **Not financial advice. Not a trading bot.**
> This repository never signs, never sends orders and never asks for a private key.
> Every tool here only reads public market data and writes to a local paper journal.
> Results shown in posts about this desk (including the $32 night) are **simulated**. Wallets mentioned in posts are real public addresses, shown only as examples. Perpetual futures with leverage can lose more than you expect. Use at your own risk.

## The 8 bots

| Bot | File | Role |
| --- | --- | --- |
| CHIEF | `agents/chief.md` | Routes the desk |
| WATCHER | `agents/watcher.md` | Finds cascades on 48 coins |
| CROWD | `agents/crowd.md` | Finds the crowded side |
| HUNTER | `agents/hunter.md` | Checks wallets that buy wicks |
| WICK | `agents/wick.md` | Paper entry at the wick |
| RISK | `agents/risk.md` | Veto |
| SIZER | `agents/sizer.md` | Paper size + the math |
| JOURNAL | `agents/journal.md` | Journal |

## The math

```
cascade   = (move in 15 min ≥ 5%) AND (volume ≥ 10× average)
max loss  = stop × leverage = 0.4% × 10 = 4% of balance
balance   = B₀ × Π(1 + lev × rᵢ)
EV/trade  = p × avg_win × lev − (1 − p) × |avg_loss| × lev
```

## Quick start

```bash
pip install -r requirements.txt && pip install -e .
python -m liqdesk.cascade ZEC --hours 168
python -m liqdesk.crowd --top 15
python -m liqdesk.wallet 0x73045e207623eed9e09f647fec7d3f3c0b4a37a1
python -m liqdesk.sizer --balance 32 --lev 10 --stop 0.4
```

## License

MIT. Provided as is, with no warranty of any kind.
