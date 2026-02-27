"""
Technical analysis helpers inspired by the Chart Lord AI video concept:
analyze patterns in price data to spot possible opportunities.
Educational use only - no guaranteed profits.
"""

import pandas as pd
import numpy as np
from typing import Tuple, Optional


def fetch_prices(symbol: str, period: str = "3mo") -> Optional[pd.DataFrame]:
    """Fetch OHLCV data using yfinance. Returns None on failure."""
    try:
        import yfinance as yf
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period)
        if df is None or df.empty or len(df) < 30:
            return None
        return df
    except Exception:
        return None


def moving_averages(df: pd.DataFrame, fast: int = 10, slow: int = 20) -> pd.DataFrame:
    """Add fast and slow moving averages."""
    out = df.copy()
    out["MA_fast"] = out["Close"].rolling(window=fast, min_periods=fast).mean()
    out["MA_slow"] = out["Close"].rolling(window=slow, min_periods=slow).mean()
    return out


def rsi(series: pd.Series, period: int = 14) -> pd.Series:
    """Relative Strength Index."""
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = (-delta).clip(lower=0)
    avg_gain = gain.rolling(window=period, min_periods=period).mean()
    avg_loss = loss.rolling(window=period, min_periods=period).mean()
    rs = avg_gain / avg_loss.replace(0, np.nan)
    return 100 - (100 / (1 + rs))


def add_rsi(df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
    """Add RSI column to dataframe."""
    out = df.copy()
    out["RSI"] = rsi(out["Close"], period)
    return out


def ma_crossover_signal(df: pd.DataFrame) -> Tuple[str, int]:
    """
    Simple MA crossover: BUY when fast MA crosses above slow, SELL when below.
    Returns (signal, strength 0-2).
    """
    if len(df) < 2:
        return "HOLD", 0
    row = df.iloc[-1]
    prev = df.iloc[-2]
    fast, slow = row.get("MA_fast"), row.get("MA_slow")
    fast_prev, slow_prev = prev.get("MA_fast"), prev.get("MA_slow")
    if pd.isna(fast) or pd.isna(slow) or pd.isna(fast_prev) or pd.isna(slow_prev):
        return "HOLD", 0
    # Cross above
    if fast_prev <= slow_prev and fast > slow:
        return "BUY", 2
    if fast_prev >= slow_prev and fast < slow:
        return "SELL", 2
    if fast > slow:
        return "BUY", 1
    if fast < slow:
        return "SELL", 1
    return "HOLD", 0


def rsi_signal(df: pd.DataFrame, overbought: float = 70, oversold: float = 30) -> Tuple[str, int]:
    """RSI-based signal: oversold -> BUY, overbought -> SELL."""
    if len(df) == 0:
        return "HOLD", 0
    r = df.iloc[-1].get("RSI")
    if pd.isna(r):
        return "HOLD", 0
    if r <= oversold:
        return "BUY", 2
    if r >= overbought:
        return "SELL", 2
    if r < 45:
        return "BUY", 1
    if r > 55:
        return "SELL", 1
    return "HOLD", 0


def combine_signals(ma_signal: str, ma_str: int, rsi_sig: str, rsi_str: int) -> Tuple[str, int]:
    """Combine MA and RSI into one signal and strength."""
    if ma_signal == rsi_sig and ma_signal != "HOLD":
        return ma_signal, max(ma_str, rsi_str) + 1  # Confluence
    if ma_signal != "HOLD":
        return ma_signal, ma_str
    if rsi_sig != "HOLD":
        return rsi_sig, rsi_str
    return "HOLD", 0
