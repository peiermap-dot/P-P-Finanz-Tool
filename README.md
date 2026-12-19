# 📊 Finanzanalyse-Tool – Top Aktien USA & Schweiz

Ein einfaches, übersichtliches Tool zum Vergleichen der aktuell besten Aktien an den US-amerikanischen und Schweizer Börsen.

## 🎯 Features

- **35 Aktien** automatisch geladen: 20 USA (S&P 500 / Dow Jones) + 15 Schweiz (SMI)
- **Live-Daten** via Yahoo Finance (kostenlos, kein API-Key nötig)
- **Kennzahlen**: Kurs, KGV (P/E), EPS, ROE, Dividendenrendite
- **Performance**: 1 Monat, 3 Monate, 1 Jahr
- **Interaktives Dashboard** mit:
  - Sortierbarer Tabelle (klick auf Spaltenköpfe)
  - Länder-Filter (USA / Schweiz / Alle)
  - 4 Charts: Top-10 Performance, KGV vs. ROE, Sektor-Verteilung, 1M vs 3M
  - Dark/Light Mode (automatisch nach Systemeinstellung)
- **Daten-Export** als CSV & JSON
- **Einheitliches Design-System** für konsistente Optik

## 📁 Projektstruktur

```
finance-tool/
├── data/
│   ├── stocks.csv       # Aktuelle Rohdaten (CSV)
│   └── stocks.json      # Aktuelle Rohdaten (JSON)
├── src/
│   └── fetch_stocks.py  # Python-Skript zum Datenabruf
├── dashboard/
│   └── index.html       # Das Dashboard (im Browser öffnen)
├── design-system.json   # Design-Tokens (Farben, Typografie, etc.)
├── requirements.txt     # Python-Dependencies
└── README.md            # Diese Datei
```

## 🚀 Schnellstart

### 1. Dependencies installieren (einmalig)

```bash
cd finance-tool
python3 -m pip install -r requirements.txt
```

### 2. Aktuelle Daten abrufen

```bash
python3 src/fetch_stocks.py
```

Das dauert ca. 10–20 Sekunden und speichert `stocks.csv` + `stocks.json` in `data/`.

### 3. Dashboard öffnen

Öffne `dashboard/index.html` **direkt im Browser** (Doppelklick oder Rechtsklick → „Öffnen mit“ → Browser deiner Wahl).

> **Hinweis:** Das Dashboard lädt die Daten per `fetch()` aus `../data/stocks.json`. Das funktioniert nur, wenn du die HTML-Datei **über einen lokalen Webserver** öffnest (wegen CORS). Einfachster Weg:

```bash
# Im finance-tool Ordner:
python3 -m http.server 8080
# Dann im Browser: http://localhost:8080/dashboard/index.html
```

Alternativ: VS Code Extension „Live Server“ nutzen.

### 4. Daten aktualisieren

Im Dashboard auf **„Daten aktualisieren“** klicken – oder das Python-Skript erneut ausführen.

## 📈 Enthaltene Aktien

### USA (20)
| Ticker | Name | Sektor |
|--------|------|--------|
| AAPL | Apple Inc. | Technology |
| MSFT | Microsoft Corp. | Technology |
| GOOGL | Alphabet Inc. | Communication Services |
| AMZN | Amazon.com Inc. | Consumer Cyclical |
| NVDA | NVIDIA Corp. | Technology |
| META | Meta Platforms Inc. | Communication Services |
| TSLA | Tesla Inc. | Consumer Cyclical |
| BRK-B | Berkshire Hathaway Inc. | Financial Services |
| JPM | JPMorgan Chase & Co. | Financial Services |
| JNJ | Johnson & Johnson | Healthcare |
| V | Visa Inc. | Financial Services |
| UNH | UnitedHealth Group Inc. | Healthcare |
| XOM | Exxon Mobil Corp. | Energy |
| PG | Procter & Gamble Co. | Consumer Defensive |
| HD | Home Depot Inc. | Consumer Cyclical |
| MA | Mastercard Inc. | Financial Services |
| MRK | Merck & Co. Inc. | Healthcare |
| CVX | Chevron Corp. | Energy |
| ABBV | AbbVie Inc. | Healthcare |
| KO | Coca-Cola Co. | Consumer Defensive |

### Schweiz (15) – SMI / SIX Swiss Exchange
| Ticker | Name | Sektor |
|--------|------|--------|
| NESN.SW | Nestlé SA | Consumer Defensive |
| NOVN.SW | Novartis AG | Healthcare |
| ROG.SW | Roche Holding AG | Healthcare |
| UBSG.SW | UBS Group AG | Financial Services |
| ZURN.SW | Zurich Insurance Group AG | Financial Services |
| ABBN.SW | ABB Ltd | Industrials |
| CFR.SW | Cie Financiere Richemont SA | Consumer Cyclical |
| LONN.SW | Lonza Group AG | Healthcare |
| SGSN.SW | SGS SA | Industrials |
| GIVN.SW | Givaudan SA | Basic Materials |
| UHR.SW | Swatch Group AG | Consumer Cyclical |
| STMN.SW | Straumann Holding AG | Healthcare |
| ADEN.SW | Adecco Group AG | Industrials |
| SCMN.SW | Swisscom AG | Communication Services |
| SKAN.SW | Straumann (Partizipationsschein) | Healthcare |

## 🔧 Anpassungen

### Andere Aktien hinzufügen
Bearbeite `src/fetch_stocks.py`:
```python
USA_TICKERS = ["AAPL", "MSFT", ...]  # Ergänzen
CH_TICKERS = ["NESN.SW", "NOVN.SW", ...]  # Ergänzen
```

### Design anpassen
Bearbeite `design-system.json` – alle Farben, Schriften, Abstände sind dort zentral definiert.

### Mehr Performance-Zeiträume
In `fetch_stocks.py` die `PERIODS`-Liste erweitern und die Berechnung anpassen.

## ⚠️ Wichtige Hinweise

- **Keine Anlageberatung** – Dieses Tool dient nur der Information und Analyse.
- **Verzögerte Kurse** – Yahoo Finance liefert keine Echtzeitkurse (oft 15–20 Min. Verzögerung).
- **Fehler möglich** – Gelegentlich liefert Yahoo Finance keine Daten für bestimmte Ticker (dann „–“ in der Tabelle).
- **Währungen** – US-Aktien in USD, Schweizer Aktien in CHF.

## 🛠 Verwendete Skills / Technologien

| Bereich | Tool / Skill |
|---------|-------------|
| Datenquelle | `yahoo-finance` Skill (yfinance Python) |
| Analyse-Konzept | `stock-market-pro`, `equity-research` Skills |
| Datenverarbeitung | `data-analysis` Skill (pandas) |
| Dashboard | `open-artifacts` Skill (HTML/JS/Chart.js) |
| Design | `design-system` Skill (JSON Tokens) |
| Backtesting-Idee | `finlab` Skill (dokumentiert, nicht implementiert) |

## 📄 Lizenz

MIT – Frei nutzbar und anpassbar.

---

**Viel Erfolg bei der Aktienanalyse!** 📈