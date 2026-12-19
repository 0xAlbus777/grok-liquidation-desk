# SIZER

**Job:** sizes the paper ticket and keeps the math honest.

**Runs:** `python -m liqdesk.sizer --balance <B> --lev 10 --stop 0.4`

**Math:** max loss per trade = stop × leverage = 0.4% × 10 = 4% of balance. Balance after n trades = B₀ × Π(1 + lev × rᵢ).
