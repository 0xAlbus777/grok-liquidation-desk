"""Grok Liquidation Desk: read-only tools. Never signs or sends orders."""
INFO = "https://api.hyperliquid.xyz/info"
COINS = ["BTC","ETH","SOL","HYPE","ZEC","XRP","DOGE","BNB","ADA","AVAX","LINK","SUI","TAO","NEAR","kPEPE","WIF","ENA","ONDO","TRUMP","LTC","BCH","DOT","APT","ARB","OP","INJ","TIA","SEI","JUP","PENDLE","AAVE","UNI","FET","RENDER","WLD","kBONK","POPCAT","KAITO","VIRTUAL","PUMP","XLM","HBAR","ATOM","FIL","ETC","MKR","LDO","STX"]
# rule of the desk (see rules/desk-rules.md)
DROP_PCT = 5.0      # price move within WINDOW_MIN
WINDOW_MIN = 15
VOL_MULT = 10.0     # volume vs average
CROWD_PCT = 70.0    # crowding proxy (see crowd.py)
STOP_PCT = 0.4
