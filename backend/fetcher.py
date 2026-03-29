import logging
from typing import Any

import yfinance as yf

logger = logging.getLogger(__name__)


def fetch_stocks(
    tickers: list[tuple[str, str]],
    fallback: dict[str, tuple[float, float, float]],
) -> list[dict[str, Any]]:
    """
    Fetch live stock data for a list of (yahoo_ticker, display_name) pairs.

    Strategy:
      1. Attempt a bulk yf.download() for all tickers.
      2. If the entire download fails → use static fallback for every ticker.
      3. If individual tickers are missing → use fallback for those rows.
    """
    symbols = [t[0] for t in tickers]

    try:
        # yfinance logs "possibly delisted" noise via Python's logging module.
        # Silence it during the download; our own logger.warning() handles diagnostics.
        yf_logger = logging.getLogger("yfinance")
        original_level = yf_logger.level
        yf_logger.setLevel(logging.CRITICAL)
        try:
            raw = yf.download(
                tickers=symbols,
                period="2d",
                interval="1d",
                progress=False,
                auto_adjust=True,
                threads=True,
            )
        finally:
            yf_logger.setLevel(original_level)
    except Exception as exc:
        logger.error("yfinance bulk download failed: %s", exc)
        return _all_fallback(tickers, fallback)

    # yfinance 1.x always returns MultiIndex columns: (field, ticker).
    # data["Close"] gives a DataFrame with tickers as columns (even for 1 ticker).
    try:
        close_df = raw["Close"]
    except KeyError:
        logger.error("No 'Close' key in yfinance response")
        return _all_fallback(tickers, fallback)

    results: list[dict[str, Any]] = []
    for symbol, display_name in tickers:
        try:
            if symbol not in close_df.columns:
                raise ValueError(f"{symbol} missing from Close DataFrame")

            series = close_df[symbol].dropna()

            if len(series) >= 2:
                prev_close = float(series.iloc[-2])
                current = float(series.iloc[-1])
            elif len(series) == 1:
                prev_close = float(series.iloc[-1])
                current = prev_close
            else:
                raise ValueError("empty price series")

            change = round(current - prev_close, 2)
            change_pct = round((change / prev_close) * 100, 2) if prev_close else 0.0

            results.append(
                {
                    "ticker": symbol,
                    "company_name": display_name,
                    "price": round(current, 2),
                    "change": change,
                    "change_pct": change_pct,
                    "currency": "INR",
                    "source": "live",
                }
            )
        except Exception as exc:
            logger.warning("Cannot parse %s (%s) — using fallback", symbol, exc)
            results.append(_fallback_row(symbol, display_name, fallback))

    return results


def _fallback_row(
    ticker: str,
    name: str,
    fallback: dict[str, tuple[float, float, float]],
) -> dict[str, Any]:
    fb = fallback.get(ticker)
    if fb:
        price, change, change_pct = fb
        return {
            "ticker": ticker,
            "company_name": name,
            "price": price,
            "change": change,
            "change_pct": change_pct,
            "currency": "INR",
            "source": "fallback",
        }
    return {
        "ticker": ticker,
        "company_name": name,
        "price": None,
        "change": None,
        "change_pct": None,
        "currency": "INR",
        "source": "unavailable",
    }


def _all_fallback(
    tickers: list[tuple[str, str]],
    fallback: dict[str, tuple[float, float, float]],
) -> list[dict[str, Any]]:
    return [_fallback_row(t, n, fallback) for t, n in tickers]
