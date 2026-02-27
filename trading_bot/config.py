# DISCLAIMER
# This bot is for EDUCATIONAL purposes only. It does NOT guarantee profits.
# Trading involves substantial risk. Never invest money you cannot afford to lose.
# Past performance and backtests do not guarantee future results.
# Use at your own risk.

# Symbols to analyze (edit as needed)
SYMBOLS = ["AAPL", "MSFT", "GOOGL", "SPY"]

# Lookback period for analysis (days)
LOOKBACK_DAYS = 60

# Moving average periods (for crossover signals)
FAST_MA = 10
SLOW_MA = 20

# RSI settings
RSI_PERIOD = 14
RSI_OVERBOUGHT = 70
RSI_OVERSOLD = 30

# Alert when signal strength is at least this (1 = any signal)
MIN_SIGNAL_STRENGTH = 1
