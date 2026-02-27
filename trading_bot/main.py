#!/usr/bin/env python3
"""
AI Trading Bot - Educational Demo
Inspired by: "Chart Lord AI" concept (pattern analysis, signals, alerts).
Video: https://youtu.be/Xpxg0u6QITc

This bot:
  - Fetches price data (yfinance)
  - Computes moving averages and RSI
  - Generates BUY/SELL/HOLD signals
  - Prints alerts to console

DISCLAIMER: For education only. No guaranteed profits. Trading involves risk.
"""

import sys
from signals import run_scan, get_alerts, format_alert
from config import SYMBOLS, MIN_SIGNAL_STRENGTH


def main():
    print("=" * 60)
    print("  AI TRADING BOT (Educational – No Guaranteed Profits)")
    print("  Inspired by Chart Lord AI style pattern analysis")
    print("=" * 60)
    print(f"  Symbols: {', '.join(SYMBOLS)}")
    print(f"  Min signal strength: {MIN_SIGNAL_STRENGTH}")
    print("=" * 60)

    results = run_scan()
    if not results:
        print("No data retrieved. Check symbols and internet.")
        sys.exit(1)

    # Summary table
    print("\n--- SIGNALS ---")
    for r in results:
        sig = r["signal"]
        strength = r["strength"]
        rsi_str = f"RSI={r['rsi']:.1f}" if r.get("rsi") is not None else "RSI=N/A"
        print(f"  {r['symbol']:8} {sig:6} (strength={strength}) {rsi_str}  Close={r['close']:.2f}")

    alerts = get_alerts(results, min_strength=MIN_SIGNAL_STRENGTH)
    if alerts:
        print("\n--- ALERTS (possible setups) ---")
        for r in alerts:
            print("  " + format_alert(r))
    else:
        print("\n--- No strong alerts at this time ---")

    print("\n" + "=" * 60)
    print("  Reminder: This is not financial advice. Trade at your own risk.")
    print("=" * 60)


if __name__ == "__main__":
    main()
