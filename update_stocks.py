import json
from datetime import datetime, timezone
import yfinance as yf

# ============================================================
# Ticker-Liste für dein Aktien-Dashboard (Yahoo Finance Format)
# - USA: ohne Suffix (z.B. AAPL, DELL, HPQ)
# - Deutschland / XETRA: .DE
# - Frankreich / Euronext Paris: .PA
# - Niederlande / Euronext Amsterdam: .AS
# - Italien / Borsa Italiana: .MI
# - Spanien / Bolsa de Madrid: .MC
# - Finnland / Nasdaq Helsinki: .HE
# ============================================================

TICKERS = [
    # --- Eigene / Vorauswahl ---
    "SNG.DE",   # Singulus Technologies
    "DELL",     # Dell Technologies
    "HPQ",      # HP Inc.

    # --- NASDAQ 100 (Auswahl der wichtigsten Schwergewichte) ---
    "AAPL", "MSFT", "NVDA", "AMZN", "META", "GOOGL", "GOOG", "TSLA",
    "AVGO", "COST", "NFLX", "TMUS", "ASML", "PEP", "CSCO", "AMD",
    "ADBE", "TXN", "QCOM", "INTU", "AMAT", "ISRG", "BKNG", "HON",
    "CMCSA", "VRTX", "AMGN", "SBUX", "PANW", "GILD", "MU", "ADI",
    "LRCX", "KLAC", "MDLZ", "ADP", "SNPS", "CDNS", "REGN", "PYPL",
    "CRWD", "MELI", "MAR", "CSX", "ORLY", "FTNT", "WDAY", "ABNB",
    "NXPI", "MNST", "CHTR", "PCAR", "MRVL", "DXCM", "ROST", "AEP",
    "KDP", "IDXX", "FAST", "PAYX", "CPRT", "EXC", "ODFL", "EA",
    "CTSH", "BKR", "VRSK", "TEAM", "XEL", "GEHC", "DDOG", "ZS",

    # --- S&P 500 (Wichtigste Werte zusätzlich zum NASDAQ 100) ---
    "BRK-B", "LLY", "JPM", "V", "UNH", "XOM", "MA", "JNJ", "WMT",
    "PG", "HD", "ABBV", "BAC", "CVX", "KO", "MRK", "ORCL", "CRM",
    "TMO", "ACN", "MCD", "DIS", "ABT", "WFC", "DHR", "VZ", "IBM",
    "PM", "GE", "CAT", "AXP", "GS", "MS", "SPGI", "BLK", "LOW",
    "RTX", "UNP", "NEE", "SYK", "PFE", "BA", "T", "COP", "UBER",
    "LMT", "ETN", "C", "TJX", "SCHW", "DE", "BMY", "MDT", "CB",
    "FI", "PLD", "NKE", "UPS", "SO", "MO", "SHW", "CI", "DUK",
    "ICE", "CME", "CL", "EOG", "MMM", "PNC", "USB", "FDX", "GM", "F",

    # --- DAX 40 (XETRA .DE) ---
    "SAP.DE",   # SAP
    "SIE.DE",   # Siemens
    "ALV.DE",   # Allianz
    "DTE.DE",   # Deutsche Telekom
    "AIR.DE",   # Airbus
    "MUV2.DE",  # Munich Re
    "MBG.DE",   # Mercedes-Benz Group
    "BMW.DE",   # BMW
    "VOW3.DE",  # Volkswagen Vz.
    "IFX.DE",   # Infineon
    "BAS.DE",   # BASF
    "BAYN.DE",  # Bayer
    "DHL.DE",   # DHL Group
    "DB1.DE",   # Deutsche Börse
    "DBK.DE",   # Deutsche Bank
    "CBK.DE",   # Commerzbank
    "ADS.DE",   # Adidas
    "RHM.DE",   # Rheinmetall
    "MRK.DE",   # Merck KGaA
    "BEI.DE",   # Beiersdorf
    "HEN3.DE",  # Henkel Vz.
    "SHL.DE",   # Siemens Healthineers
    "ENR.DE",   # Siemens Energy
    "FRE.DE",   # Fresenius
    "FME.DE",   # Fresenius Medical Care
    "HEI.DE",   # Heidelberg Materials
    "HNR1.DE",  # Hannover Rück
    "EOAN.DE",  # E.ON
    "RWE.DE",   # RWE
    "VNA.DE",   # Vonovia
    "MTX.DE",   # MTU Aero Engines
    "DTG.DE",   # Daimler Truck
    "P911.DE",  # Porsche AG
    "PAH3.DE",  # Porsche SE
    "QIA.DE",   # Qiagen
    "SRT3.DE",  # Sartorius Vz.
    "SY1.DE",   # Symrise
    "ZAL.DE",   # Zalando
    "BNR.DE",   # Brenntag
    "CON.DE",   # Continental

    # --- EURO STOXX 50 (zusätzlich zu den bereits oben enthaltenen DAX-Werten) ---
    "ASML.AS",  # ASML Holding (NL)
    "INGA.AS",  # ING Groep (NL)
    "AD.AS",    # Ahold Delhaize (NL)
    "PHIA.AS",  # Philips (NL)
    "WKL.AS",   # Wolters Kluwer (NL)
    "PRX.AS",   # Prosus (NL)
    "MC.PA",    # LVMH (FR)
    "OR.PA",    # L'Oréal (FR)
    "RMS.PA",   # Hermès (FR)
    "TTE.PA",   # TotalEnergies (FR)
    "SAN.PA",   # Sanofi (FR)
    "SU.PA",    # Schneider Electric (FR)
    "AI.PA",    # Air Liquide (FR)
    "BNP.PA",   # BNP Paribas (FR)
    "CS.PA",    # AXA (FR)
    "EL.PA",    # EssilorLuxottica (FR)
    "SAF.PA",   # Safran (FR)
    "DG.PA",    # Vinci (FR)
    "BN.PA",    # Danone (FR)
    "KER.PA",   # Kering (FR)
    "RI.PA",    # Pernod Ricard (FR)
    "SGO.PA",   # Saint-Gobain (FR)
    "STMPA.PA", # STMicroelectronics (FR)
    "ENEL.MI",  # Enel (IT)
    "ISP.MI",   # Intesa Sanpaolo (IT)
    "UCG.MI",   # UniCredit (IT)
    "ENI.MI",   # Eni (IT)
    "RACE.MI",  # Ferrari (IT)
    "STLAM.MI", # Stellantis (IT)
    "SAN.MC",   # Banco Santander (ES)
    "BBVA.MC",  # BBVA (ES)
    "ITX.MC",   # Inditex (ES)
    "IBE.MC",   # Iberdrola (ES)
    "NOKIA.HE", # Nokia (FI)
    "NDA-FI.HE",# Nordea Bank (FI)
    "ABI.BR",   # Anheuser-Busch InBev (BE)
    "FLTR.IR",  # Flutter Entertainment (IE)
]

# Duplikate automatisch entfernen, Reihenfolge behalten
UNIQUE_TICKERS = list(dict.fromkeys(TICKERS))


def get_series(ticker_obj, period, interval):
    hist = ticker_obj.history(period=period, interval=interval)
    if hist.empty or "Close" not in hist:
        return [], 0.0
    closes = [round(float(x), 2) for x in hist["Close"].dropna().tolist()]
    if len(closes) < 2:
        return closes, 0.0
    first_val = closes[0]
    if first_val == 0:
        return closes, 0.0
    change_pct = round(((closes[-1] - first_val) / first_val) * 100, 2)
    return closes, change_pct


def main():
    output = {
        "updated_at": datetime.now(timezone.utc).strftime("%d.%m.%Y %H:%M UTC"),
        "count": 0,
        "stocks": {}
    }

    total = len(UNIQUE_TICKERS)
    for idx, symbol in enumerate(UNIQUE_TICKERS, start=1):
        try:
            t = yf.Ticker(symbol)
            d1, c1 = get_series(t, "1d", "15m")
            m1, cm1 = get_series(t, "1mo", "1d")
            m3, cm3 = get_series(t, "3mo", "1d")
            m6, cm6 = get_series(t, "6mo", "1d")
            y1, cy1 = get_series(t, "1y", "1wk")

            price = d1[-1] if d1 else (m1[-1] if m1 else 0.0)
            if price == 0.0:
                print(f"[{idx}/{total}] ÜBERSPRUNGEN (keine Daten): {symbol}")
                continue

            output["stocks"][symbol] = {
                "price": price,
                "1d": d1, "change_1d": c1,
                "1m": m1, "change_1m": cm1,
                "3m": m3, "change_3m": cm3,
                "6m": m6, "change_6m": cm6,
                "1y": y1, "change_1y": cy1,
            }
            print(f"[{idx}/{total}] OK: {symbol} ({price})")
        except Exception as e:
            print(f"[{idx}/{total}] FEHLER bei {symbol}: {e}")

    output["count"] = len(output["stocks"])

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False)

    print(f"\nFertig! {output['count']} von {total} Aktien in data.json gespeichert.")


if __name__ == "__main__":
    main()
