# Setup inside Grok Bot

Paste this into Grok Bot:

```
Clone github.com/0xAlbus777/grok-liquidation-desk on your cloud computer and follow SETUP.md.
Create one group chat called "Liquidation Desk" with 8 Bots, one per file in agents/. CHIEF leads.
Load rules/desk-rules.md into every Bot.
Run in paper mode only. Never ask me for a private key.
```

## Steps

1. Install: `pip install -r requirements.txt && pip install -e .`
2. WATCHER: `python -m liqdesk.cascade --all --hours 24` lists every cascade of the last day.
3. CROWD: `python -m liqdesk.crowd --top 15` shows which side is crowded.
4. HUNTER: `python -m liqdesk.wallet <address>` checks if a wallet buys wicks.
5. WICK waits for the first reversal candle, RISK checks the stop, SIZER runs `python -m liqdesk.sizer --balance 32`.
6. JOURNAL writes the paper ticket.
7. Paper trade for at least 7 days before anything else.

There is no live mode in this repository. Anything beyond paper is your own decision and your own code.
