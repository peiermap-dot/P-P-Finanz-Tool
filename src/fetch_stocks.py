"""
Finanzanalyse-Tool: Aktienkurse für USA und Schweiz abrufen.
Nutzt yfinance (Yahoo Finance) – kein API-Schlüssel erforderlich.
Speichert Ergebnisse als CSV und JSON im data/-Ordner.
"""

import yfinance as yf
import pandas as pd
import json
import os
from datetime import datetime

# ---------- Konfiguration ----------
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(DATA_DIR, exist_ok=True)

# USA – repräsentative große Aktien (S&P 500 / Dow Jones)
USA_TICKERS = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "META", "TSLA",
    "BRK-B", "JPM", "JNJ", "V", "UNH", "XOM", "PG", "HD",
    "MA", "MRK", "CVX", "ABBV", "KO"
]

# Schweiz – SMI / SIX Swiss Exchange (Ticker mit .SW Suffix)
CH_TICKERS = [
    "NESN.SW", "NOVN.SW", "ROG.SW", "UBSG.SW", "ZURN.SW",
    "ABBN.SW", "CFR.SW", "LONN.SW", "SGSN.SW", "GIVN.SW",
    "UHR.SW", "STMN.SW", "ADEN.SW", "SCMN.SW", "SKAN.SW"
]

PERIODS = ["1mo", "3mo", "6mo", "1y", "2y", "5y"]


def fetch_stock_data(tickers, country_label):
    """Holt Kurse und Kennzahlen für eine Liste von Tickern."""
    rows = []

    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            info = stock.info or {}

            # Aktueller Kurs und Basis-Kennzahlen
            current_price = info.get("currentPrice") or info.get("regularMarketPrice")
            previous_close = info.get("previousClose")

            # Performance berechnen (1 Monat, 3 Monate, 1 Jahr)
            perf_1mo = perf_3mo = perf_1y = None
            try:
                hist = stock.history(period="1y")
                if not hist.empty and len(hist) > 20:
                    start_price = hist["Close"].iloc[0]
                    price_1mo_ago = hist["Close"].iloc[-21] if len(hist) >= 21 else start_price
                    price_3mo_ago = hist["Close"].iloc[-63] if len(hist) >= 63 else start_price

                    if current_price:
                        perf_1mo = (current_price / price_1mo_ago - 1) * 100
                        perf_3mo = (current_price / price_3mo_ago - 1) * 100
                        perf_1y = (current_price / start_price - 1) * 100
            except Exception:
                pass

            rows.append({
                "ticker": ticker,
                "country": country_label,
                "name": info.get("longName", ticker),
                "sector": info.get("sector", "Unbekannt"),
                "price": round(current_price, 2) if current_price else None,
                "currency": info.get("currency", "USD"),
                "pe_ratio": round(info.get("trailingPE"), 2) if info.get("trailingPE") else None,
                "eps": round(info.get("trailingEps"), 2) if info.get("trailingEps") else None,
                "roe": round(info.get("returnOnEquity", 0) * 100, 2) if info.get("returnOnEquity") else None,
                "dividend_yield": round(info.get("dividendYield", 0) * 100, 2) if info.get("dividendYield") else None,
                "perf_1mo": round(perf_1mo, 2) if perf_1mo is not None else None,
                "perf_3mo": round(perf_3mo, 2) if perf_3mo is not None else None,
                "perf_1y": round(perf_1y, 2) if perf_1y is not None else None,
                "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            })
            print(f"✓ {ticker} ({country_label}) geladen")

        except Exception as e:
            print(f"✗ {ticker} ({country_label}): Fehler – {e}")
            rows.append({
                "ticker": ticker,
                "country": country_label,
                "name": ticker,
                "sector": "Fehler",
                "price": None,
                "currency": "USD" if country_label == "USA" else "CHF",
                "pe_ratio": None,
                "eps": None,
                "roe": None,
                "dividend_yield": None,
                "perf_1mo": None,
                "perf_3mo": None,
                "perf_1y": None,
                "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "error": str(e),
            })

    return rows


def main():
    all_rows = []

    print("=" * 60)
    print("Lade US-Aktiendaten...")
    print("=" * 60)
    usa_rows = fetch_stock_data(USA_TICKERS, "USA")
    all_rows.extend(usa_rows)

    print("\n" + "=" * 60)
    print("Lade Schweizer Aktiendaten...")
    print("=" * 60)
    ch_rows = fetch_stock_data(CH_TICKERS, "Schweiz")
    all_rows.extend(ch_rows)

    # Als DataFrame speichern
    df = pd.DataFrame(all_rows)

    csv_path = os.path.join(DATA_DIR, "stocks.csv")
    json_path = os.path.join(DATA_DIR, "stocks.json")

    df.to_csv(csv_path, index=False, encoding="utf-8")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(all_rows, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 60)
    print(f"Fertig! {len(all_rows)} Aktien gespeichert.")
    print(f"CSV:  {csv_path}")
    print(f"JSON: {json_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()