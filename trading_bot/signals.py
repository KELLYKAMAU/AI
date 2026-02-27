"""
Signal generator: scans symbols, runs analysis, produces alerts.
Inspired by Chart Lord AI idea: "scan data in seconds, spot patterns, alert when something interesting appears."
Educational only - no guaranteed profits.
"""

import pandas as pd
from datetime import datetime
from typing import List, Dict, Any, Optional

from config import SYMBOLS, LOOKBACK_DAYS, FAST_MA, SLOW_MA, RSI_PERIOD, RSI_OVERBOUGHT, RSI_OVERSOLD, MIN_SIGNAL_STRENGTH
from analyzer import fetch_prices, moving_averages, add_rsi, ma_crossover_signal, rsi_signal, combine_signals


def analyze_symbol(symbol: str) -> Optional[Dict[str, Any]]:
    """Run full analysis for one symbol. Returns dict with signal and metadata or None."""
    period = f"{max(LOOKBACK_DAYS, 90)}d"
    df = fetch_prices(symbol, period=period)
    if df is None or len(df) < SLOW_MA:
        return None

    df = moving_averages(df, fast=FAST_MA, slow=SLOW_MA)
    df = add_rsi(df, period=RSI_PERIOD)

    ma_sig, ma_str = ma_crossover_signal(df)
    rsi_sig_str, rsi_str = rsi_signal(df, overbought=RSI_OVERBOUGHT, oversold=RSI_OVERSOLD)
    signal, strength = combine_signals(ma_sig, ma_str, rsi_sig_str, rsi_str)

    last = df.iloc[-1]
    return {
        "symbol": symbol,
        "signal": signal,
        "strength": strength,
        "close": float(last["Close"]),
        "ma_fast": float(last["MA_fast"]) if pd.notna(last.get("MA_fast")) else None,
        "ma_slow": float(last["MA_slow"]) if pd.notna(last.get("MA_slow")) else None,
        "rsi": float(last["RSI"]) if pd.notna(last.get("RSI")) else None,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }


def run_scan(symbols: Optional[List[str]] = None) -> List[Dict[str, Any]]:
    """Scan all symbols and return list of results (including HOLD)."""
    symbols = symbols or SYMBOLS
    results = []
    for symbol in symbols:
        r = analyze_symbol(symbol)
        if r is not None:
            results.append(r)
    return results


def get_alerts(results: List[Dict[str, Any]], min_strength: int = MIN_SIGNAL_STRENGTH) -> List[Dict[str, Any]]:
    """Filter to only actionable alerts (BUY/SELL with strength >= min_strength)."""
    return [r for r in results if r["signal"] != "HOLD" and r["strength"] >= min_strength]


def format_alert(r: Dict[str, Any]) -> str:
    """Human-readable one-line alert."""
    parts = [f"[{r['signal']}] {r['symbol']} @ {r['close']:.2f}"]
    if r.get("rsi") is not None:
        parts.append(f"RSI={r['rsi']:.1f}")
    parts.append(f"(strength={r['strength']})")
    return " | ".join(parts)
