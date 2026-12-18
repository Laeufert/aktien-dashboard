import json
import urllib.request
from datetime import datetime, timezone
from io import StringIO
import pandas as pd
import yfinance as yf

# ==============================================================================
# Vollständige & zuverlässige Aktien-Konfiguration (OHNE Wikipedia-Blockade!)
# - S&P 500: Wird von DataHub/GitHub CSV geladen (fallback-sicher)
# - NASDAQ 100: Komplett fest hinterlegt (alle ~100 Werte, keine Blockade!)
# - DAX 40 & EURO STOXX 50: Komplett fest hinterlegt (.DE, .PA, .AS, .MI, ...)
# ==============================================================================

SP500_CSV_URL = "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/main/data/constituents.csv"


def load_sp500_from_github():
    req = urllib.request.Request(SP500_CSV_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        csv_text = resp.read().decode("utf-8", errors="ignore")
    df = pd.read_csv(StringIO(csv_text))
    items = []
    for _, row in df.iterrows():
        raw_sym = str(row["Symbol"]).strip()
        symbol = raw_sym.replace(".", "-")
        name = str(row["Security"]).strip()
        if not symbol or symbol.lower() == "nan":
            continue
        items.append({
            "symbol": symbol,
            "name": name,
            "currency": "$",
            "indices": ["S&P 500"],
        })
    print(f"GitHub CSV S&P 500 geladen: {len(items)} Werte")
    return items


# Vollständiger NASDAQ 100 (fest hinterlegt -> 100% zuverlässig!)
NASDAQ_100 = [
    ("AAPL", "Apple"), ("ABNB", "Airbnb"), ("ADBE", "Adobe"), ("ADI", "Analog Devices"),
    ("ADP", "ADP"), ("ADSK", "Autodesk"), ("AEP", "American Electric Power"), ("AMAT", "Applied Materials"),
    ("AMD", "AMD"), ("AMGN", "Amgen"), ("AMZN", "Amazon"), ("ANSS", "ANSYS"),
    ("APP", "AppLovin"), ("ARM", "Arm Holdings"), ("ASML", "ASML Holding (US)"), ("AVGO", "Broadcom"),
    ("AZN", "AstraZeneca (US)"), ("BIIB", "Biogen"), ("BKNG", "Booking Holdings"), ("BKR", "Baker Hughes"),
    ("CCEP", "Coca-Cola Europacific"), ("CDNS", "Cadence Design"), ("CDW", "CDW Corporation"), ("CEG", "Constellation Energy"),
    ("CHTR", "Charter Communications"), ("CMCSA", "Comcast"), ("COST", "Costco Wholesale"), ("CPRT", "Copart"),
    ("CRWD", "CrowdStrike"), ("CSCO", "Cisco Systems"), ("CSGP", "CoStar Group"), ("CSX", "CSX Corporation"),
    ("CTAS", "Cintas"), ("CTSH", "Cognizant"), ("DASH", "DoorDash"), ("DDOG", "Datadog"),
    ("DXCM", "Dexcom"), ("EA", "Electronic Arts"), ("EXC", "Exelon"), ("FANG", "Diamondback Energy"),
    ("FAST", "Fastenal"), ("FTNT", "Fortinet"), ("GEHC", "GE HealthCare"), ("GFS", "GlobalFoundries"),
    ("GILD", "Gilead Sciences"), ("GOOG", "Alphabet C"), ("GOOGL", "Alphabet A"), ("HON", "Honeywell"),
    ("IDXX", "IDEXX Laboratories"), ("INTC", "Intel"), ("INTU", "Intuit"), ("ISRG", "Intuitive Surgical"),
    ("KDP", "Keurig Dr Pepper"), ("KHC", "Kraft Heinz"), ("KLAC", "KLA Corporation"), ("LIN", "Linde"),
    ("LRCX", "Lam Research"), ("LULU", "Lululemon Athletica"), ("MAR", "Marriott"), ("MCHP", "Microchip Technology"),
    ("MDLZ", "Mondelez"), ("MELI", "MercadoLibre"), ("META", "Meta Platforms"), ("MNST", "Monster Beverage"),
    ("MRVL", "Marvell Technology"), ("MSFT", "Microsoft"), ("MSTR", "MicroStrategy"), ("MU", "Micron Technology"),
    ("NFLX", "Netflix"), ("NVDA", "NVIDIA"), ("NXPI", "NXP Semiconductors"), ("ODFL", "Old Dominion Freight"),
    ("ON", "ON Semiconductor"), ("ORLY", "O'Reilly Automotive"), ("PANW", "Palo Alto Networks"), ("PAYX", "Paychex"),
    ("PCAR", "PACCAR"), ("PDD", "PDD Holdings"), ("PEP", "PepsiCo"), ("PLTR", "Palantir Technologies"),
    ("PYPL", "PayPal"), ("QCOM", "Qualcomm"), ("REGN", "Regeneron"), ("ROP", "Roper Technologies"),
    ("ROST", "Ross Stores"), ("SBUX", "Starbucks"), ("SNPS", "Synopsys"), ("TEAM", "Atlassian"),
    ("TMUS", "T-Mobile US"), ("TSLA", "Tesla"), ("TTD", "The Trade Desk"), ("TTWO", "Take-Two Interactive"),
    ("TXN", "Texas Instruments"), ("VRSK", "Verisk Analytics"), ("VRTX", "Vertex Pharmaceuticals"), ("WBD", "Warner Bros. Discovery"),
    ("WDAY", "Workday"), ("XEL", "Xcel Energy"), ("ZS", "Zscaler"),
]


STATIC_DEFINITIONS = [
    # --- Eigene / Vorauswahl ---
    {"symbol": "SNG.DE", "name": "Singulus Technologies", "currency": "€", "indices": ["Vorauswahl"]},
    {"symbol": "DELL",   "name": "Dell Technologies",     "currency": "$", "indices": ["S&P 500", "Vorauswahl"]},
    {"symbol": "HPQ",    "name": "HP Inc.",               "currency": "$", "indices": ["S&P 500", "Vorauswahl"]},
    {"symbol": "AAPL",   "name": "Apple",                 "currency": "$", "indices": ["NASDAQ 100", "S&P 500", "Favoriten"]},
    {"symbol": "NVDA",   "name": "NVIDIA",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500", "Favoriten"]},

    # --- DAX 40 (XETRA .DE) ---
    {"symbol": "SAP.DE",  "name": "SAP",                   "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "SIE.DE",  "name": "Siemens",               "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "ALV.DE",  "name": "Allianz",               "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "DTE.DE",  "name": "Deutsche Telekom",      "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "AIR.DE",  "name": "Airbus",                "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "MUV2.DE", "name": "Munich Re",             "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "MBG.DE",  "name": "Mercedes-Benz Group",   "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "BMW.DE",  "name": "BMW",                   "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "VOW3.DE", "name": "Volkswagen Vz.",        "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "IFX.DE",  "name": "Infineon",              "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "BAS.DE",  "name": "BASF",                  "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "BAYN.DE", "name": "Bayer",                 "currency": "€", "indices": ["DAX"]},
    {"symbol": "DHL.DE",  "name": "DHL Group",             "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "DB1.DE",  "name": "Deutsche Börse",        "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "DBK.DE",  "name": "Deutsche Bank",         "currency": "€", "indices": ["DAX"]},
    {"symbol": "CBK.DE",  "name": "Commerzbank",           "currency": "€", "indices": ["DAX"]},
    {"symbol": "ADS.DE",  "name": "Adidas",                "currency": "€", "indices": ["DAX", "EURO STOXX 50"]},
    {"symbol": "RHM.DE",  "name": "Rheinmetall",           "currency": "€", "indices": ["DAX"]},
    {"symbol": "MRK.DE",  "name": "Merck KGaA",            "currency": "€", "indices": ["DAX"]},
    {"symbol": "BEI.DE",  "name": "Beiersdorf",            "currency": "€", "indices": ["DAX"]},
    {"symbol": "HEN3.DE", "name": "Henkel Vz.",            "currency": "€", "indices": ["DAX"]},
    {"symbol": "SHL.DE",  "name": "Siemens Healthineers",  "currency": "€", "indices": ["DAX"]},
    {"symbol": "ENR.DE",  "name": "Siemens Energy",        "currency": "€", "indices": ["DAX"]},
    {"symbol": "FRE.DE",  "name": "Fresenius",             "currency": "€", "indices": ["DAX"]},
    {"symbol": "FME.DE",  "name": "Fresenius Medical Care","currency": "€", "indices": ["DAX"]},
    {"symbol": "HEI.DE",  "name": "Heidelberg Materials",  "currency": "€", "indices": ["DAX"]},
    {"symbol": "HNR1.DE", "name": "Hannover Rück",         "currency": "€", "indices": ["DAX"]},
    {"symbol": "EOAN.DE", "name": "E.ON",                  "currency": "€", "indices": ["DAX"]},
    {"symbol": "RWE.DE",  "name": "RWE",                   "currency": "€", "indices": ["DAX"]},
    {"symbol": "VNA.DE",  "name": "Vonovia",               "currency": "€", "indices": ["DAX"]},
    {"symbol": "MTX.DE",  "name": "MTU Aero Engines",      "currency": "€", "indices": ["DAX"]},
    {"symbol": "DTG.DE",  "name": "Daimler Truck",         "currency": "€", "indices": ["DAX"]},
    {"symbol": "P911.DE", "name": "Porsche AG",            "currency": "€", "indices": ["DAX"]},
    {"symbol": "PAH3.DE", "name": "Porsche SE",            "currency": "€", "indices": ["DAX"]},
    {"symbol": "QIA.DE",  "name": "Qiagen",                "currency": "€", "indices": ["DAX"]},
    {"symbol": "SRT3.DE", "name": "Sartorius Vz.",         "currency": "€", "indices": ["DAX"]},
    {"symbol": "SY1.DE",  "name": "Symrise",               "currency": "€", "indices": ["DAX"]},
    {"symbol": "ZAL.DE",  "name": "Zalando",               "currency": "€", "indices": ["DAX"]},
    {"symbol": "BNR.DE",  "name": "Brenntag",              "currency": "€", "indices": ["DAX"]},
    {"symbol": "CON.DE",  "name": "Continental",           "currency": "€", "indices": ["DAX"]},

    # --- EURO STOXX 50 (zusätzlich zu DAX) ---
    {"symbol": "ASML.AS",  "name": "ASML Holding",          "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "INGA.AS",  "name": "ING Groep",             "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "AD.AS",    "name": "Ahold Delhaize",        "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "PHIA.AS",  "name": "Philips",               "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "WKL.AS",   "name": "Wolters Kluwer",        "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "PRX.AS",   "name": "Prosus",                "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "MC.PA",    "name": "LVMH",                  "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "OR.PA",    "name": "L'Oréal",               "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "RMS.PA",   "name": "Hermès",                "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "TTE.PA",   "name": "TotalEnergies",         "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "SAN.PA",   "name": "Sanofi",                "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "SU.PA",    "name": "Schneider Electric",    "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "AI.PA",    "name": "Air Liquide",           "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "BNP.PA",   "name": "BNP Paribas",           "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "CS.PA",    "name": "AXA",                   "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "EL.PA",    "name": "EssilorLuxottica",      "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "SAF.PA",   "name": "Safran",                "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "DG.PA",    "name": "Vinci",                 "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "BN.PA",    "name": "Danone",                "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "KER.PA",   "name": "Kering",                "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "RI.PA",    "name": "Pernod Ricard",         "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "SGO.PA",   "name": "Saint-Gobain",          "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "STMPA.PA", "name": "STMicroelectronics",    "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "ENEL.MI",  "name": "Enel",                  "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "ISP.MI",   "name": "Intesa Sanpaolo",       "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "UCG.MI",   "name": "UniCredit",             "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "ENI.MI",   "name": "Eni",                   "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "RACE.MI",  "name": "Ferrari",               "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "STLAM.MI", "name": "Stellantis",            "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "SAN.MC",   "name": "Banco Santander",       "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "BBVA.MC",  "name": "BBVA",                  "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "ITX.MC",   "name": "Inditex",               "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "IBE.MC",   "name": "Iberdrola",             "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "NOKIA.HE", "name": "Nokia",                 "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "NDA-FI.HE","name": "Nordea Bank",           "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "ABI.BR",   "name": "Anheuser-Busch InBev",  "currency": "€", "indices": ["EURO STOXX 50"]},
    {"symbol": "FLTR.IR",  "name": "Flutter Entertainment", "currency": "€", "indices": ["EURO STOXX 50"]},
]


def build_merged_definitions():
    merged = {}

    def add_item(item):
        sym = item["symbol"]
        if sym not in merged:
            merged[sym] = {
                "symbol": sym,
                "name": item["name"],
                "currency": item["currency"],
                "indices": list(dict.fromkeys(item["indices"])),
            }
        else:
            for idx_name in item["indices"]:
                if idx_name not in merged[sym]["indices"]:
                    merged[sym]["indices"].append(idx_name)

    for item in STATIC_DEFINITIONS:
        add_item(item)

    for sym, name in NASDAQ_100:
        add_item({
            "symbol": sym,
            "name": name,
            "currency": "$",
            "indices": ["NASDAQ 100"],
        })

    try:
        for item in load_sp500_from_github():
            add_item(item)
    except Exception as e:
        print(f"WARNUNG: S&P 500 CSV konnte nicht geladen werden: {e}")

    return list(merged.values())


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
    definitions = build_merged_definitions()
    total = len(definitions)
    print(f"\nStarte Kursabruf für insgesamt {total} eindeutige Aktien...\n")

    output = {
        "updated_at": datetime.now(timezone.utc).strftime("%d.%m.%Y %H:%M UTC"),
        "count": 0,
        "stocks": {}
    }

    for idx, item in enumerate(definitions, start=1):
        symbol = item["symbol"]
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
                "symbol": symbol,
                "name": item["name"],
                "currency": item["currency"],
                "indices": item["indices"],
                "price": price,
                "1d": d1, "change_1d": c1,
                "1m": m1, "change_1m": cm1,
                "3m": m3, "change_3m": cm3,
                "6m": m6, "change_6m": cm6,
                "1y": y1, "change_1y": cy1,
            }
            if idx % 25 == 0 or idx == total:
                print(f"[{idx}/{total}] Fortschritt: {len(output['stocks'])} Aktien gespeichert")
        except Exception as e:
            print(f"[{idx}/{total}] FEHLER bei {symbol}: {e}")

    output["count"] = len(output["stocks"])

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False)

    print(f"\nFertig! {output['count']} von {total} Aktien in data.json gespeichert.")


main()
