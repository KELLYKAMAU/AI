# AI Trading Bot (Educational)

Demo trading bot inspired by the **Chart Lord AI** video: it analyzes price data, computes simple technical indicators (moving averages, RSI), and outputs BUY/SELL/HOLD signals and alerts.

**Video reference:** [What is Chart-Lord AI? How does it work?](https://youtu.be/Xpxg0u6QITc)

## ⚠️ Disclaimer

- **Educational use only.** Not financial or investment advice.
- **No guaranteed profits.** Trading involves substantial risk.
- Never invest money you cannot afford to lose.
- Past or backtested results do not guarantee future performance.

## Requirements

- Python 3.8+
- `yfinance`, `pandas`, `numpy`

## Setup

```bash
cd trading_bot
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

This will:

1. Fetch recent price data for the symbols in `config.py` (default: AAPL, MSFT, GOOGL, SPY).
2. Compute fast/slow moving averages and RSI.
3. Generate BUY/SELL/HOLD signals and print a summary.
4. Print **alerts** when there is a BUY or SELL signal above the minimum strength.

## Configuration

Edit `config.py`:

- `SYMBOLS` – list of tickers to analyze.
- `LOOKBACK_DAYS` – how much history to use.
- `FAST_MA` / `SLOW_MA` – moving average lengths for crossover.
- `RSI_PERIOD`, `RSI_OVERBOUGHT`, `RSI_OVERSOLD` – RSI settings.
- `MIN_SIGNAL_STRENGTH` – minimum strength (1 or 2) to show an alert.

## Concepts (from the video)

- **Pattern analysis:** Uses past price patterns (MA crossover, RSI) to highlight possible setups.
- **Speed:** Automates scanning so you don’t have to watch charts manually.
- **Signals and alerts:** Prints when the logic detects a possible BUY or SELL setup.
- **No guarantees:** The video states that predictions are never 100% certain; this bot is built in that spirit.

## Project layout

- `config.py` – symbols and indicator parameters.
- `analyzer.py` – price fetch, moving averages, RSI, signal logic.
- `signals.py` – scan runner and alert formatting.
- `main.py` – entry point; runs scan and prints signals and alerts.

## Honest assessment of Chartlord AI

See **`../CHARTLORD_AI_ASSESSMENT.md`** for a clear, honest take on whether Chartlord AI is a reliable way to make money or overhyped.
