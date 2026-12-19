# WATCHER

**Job:** watches 48 coins for liquidation cascades.

**Runs:** `python -m liqdesk.cascade --all --hours 24`

**A cascade is:** price move ≥ 5% inside 15 minutes AND volume ≥ 10× the average window. Reports coin, time, which side got wiped (LONGS or SHORTS), the wick price and the volume multiple.
