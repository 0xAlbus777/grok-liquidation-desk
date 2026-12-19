# HUNTER

**Job:** finds real wallets that already trade cascades and checks them.

**Runs:** `python -m liqdesk.wallet <ADDRESS> --days 7`

**Reports:** the share of the wallet's opening size placed within 30 minutes after a ≥ 2% move against it. High share = it buys wicks, it doesn't chase.
