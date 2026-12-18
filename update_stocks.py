import json
from datetime import datetime, timezone
import yfinance as yf

# ==============================================================================
# Zentrale Aktien-Konfiguration für dein Dashboard
# Jede Aktie wird hier EINMAL definiert (Ticker, Anzeigename, Währung, Indizes)
# und von der index.html automatisch auf die passenden Tabs verteilt!
# ==============================================================================

STOCK_DEFINITIONS = [
    # --- Eigene / Vorauswahl ---
    {"symbol": "SNG.DE", "name": "Singulus Technologies", "currency": "€", "indices": ["Vorauswahl"]},
    {"symbol": "DELL",   "name": "Dell Technologies",     "currency": "$", "indices": ["S&P 500", "Vorauswahl"]},
    {"symbol": "HPQ",    "name": "HP Inc.",               "currency": "$", "indices": ["S&P 500", "Vorauswahl"]},

    # --- NASDAQ 100 ---
    {"symbol": "AAPL",  "name": "Apple",                 "currency": "$", "indices": ["NASDAQ 100", "S&P 500", "Favoriten"]},
    {"symbol": "MSFT",  "name": "Microsoft",             "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "NVDA",  "name": "NVIDIA",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500", "Favoriten"]},
    {"symbol": "AMZN",  "name": "Amazon",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "META",  "name": "Meta Platforms",        "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "GOOGL", "name": "Alphabet A",            "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "GOOG",  "name": "Alphabet C",            "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "TSLA",  "name": "Tesla",                 "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "AVGO",  "name": "Broadcom",              "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "COST",  "name": "Costco Wholesale",      "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "NFLX",  "name": "Netflix",               "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "TMUS",  "name": "T-Mobile US",           "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ASML",  "name": "ASML Holding (US)",     "currency": "$", "indices": ["NASDAQ 100"]},
    {"symbol": "PEP",   "name": "PepsiCo",               "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "CSCO",  "name": "Cisco Systems",         "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "AMD",   "name": "AMD",                   "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ADBE",  "name": "Adobe",                 "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "TXN",   "name": "Texas Instruments",     "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "QCOM",  "name": "Qualcomm",              "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "INTU",  "name": "Intuit",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "AMAT",  "name": "Applied Materials",     "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ISRG",  "name": "Intuitive Surgical",    "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "BKNG",  "name": "Booking Holdings",      "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "HON",   "name": "Honeywell",             "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "CMCSA", "name": "Comcast",               "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "VRTX",  "name": "Vertex Pharmaceuticals","currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "AMGN",  "name": "Amgen",                 "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "SBUX",  "name": "Starbucks",             "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "PANW",  "name": "Palo Alto Networks",    "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "GILD",  "name": "Gilead Sciences",       "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "MU",    "name": "Micron Technology",     "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ADI",   "name": "Analog Devices",        "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "LRCX",  "name": "Lam Research",          "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "KLAC",  "name": "KLA Corporation",       "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "MDLZ",  "name": "Mondelez",              "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ADP",   "name": "ADP",                   "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "SNPS",  "name": "Synopsys",              "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "CDNS",  "name": "Cadence Design",        "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "REGN",  "name": "Regeneron",             "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "PYPL",  "name": "PayPal",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "CRWD",  "name": "CrowdStrike",           "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "MELI",  "name": "MercadoLibre",          "currency": "$", "indices": ["NASDAQ 100"]},
    {"symbol": "MAR",   "name": "Marriott",              "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "CSX",   "name": "CSX Corporation",       "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ORLY",  "name": "O'Reilly Automotive",   "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "FTNT",  "name": "Fortinet",              "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "WDAY",  "name": "Workday",               "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ABNB",  "name": "Airbnb",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "NXPI",  "name": "NXP Semiconductors",    "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "MNST",  "name": "Monster Beverage",      "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "CHTR",  "name": "Charter Communications","currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "PCAR",  "name": "PACCAR",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "MRVL",  "name": "Marvell Technology",    "currency": "$", "indices": ["NASDAQ 100"]},
    {"symbol": "DXCM",  "name": "Dexcom",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ROST",  "name": "Ross Stores",           "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "AEP",   "name": "American Electric Power","currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "KDP",   "name": "Keurig Dr Pepper",      "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "IDXX",  "name": "IDEXX Laboratories",    "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "FAST",  "name": "Fastenal",              "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "PAYX",  "name": "Paychex",               "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "CPRT",  "name": "Copart",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "EXC",   "name": "Exelon",                "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "ODFL",  "name": "Old Dominion Freight",  "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "EA",    "name": "Electronic Arts",       "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "CTSH",  "name": "Cognizant",             "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "BKR",   "name": "Baker Hughes",          "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "VRSK",  "name": "Verisk Analytics",      "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "TEAM",  "name": "Atlassian",             "currency": "$", "indices": ["NASDAQ 100"]},
    {"symbol": "XEL",   "name": "Xcel Energy",           "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "GEHC",  "name": "GE HealthCare",         "currency": "$", "indices": ["NASDAQ 100", "S&P 500"]},
    {"symbol": "DDOG",  "name": "Datadog",               "currency": "$", "indices": ["NASDAQ 100"]},
    {"symbol": "ZS",    "name": "Zscaler",               "currency": "$", "indices": ["NASDAQ 100"]},

    # --- Weitere S&P 500 Schwergewichte ---
    {"symbol": "BRK-B", "name": "Berkshire Hathaway",    "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "LLY",   "name": "Eli Lilly",             "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "JPM",   "name": "JPMorgan Chase",        "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "V",     "name": "Visa",                  "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "UNH",   "name": "UnitedHealth Group",    "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "XOM",   "name": "ExxonMobil",            "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "MA",    "name": "Mastercard",            "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "JNJ",   "name": "Johnson & Johnson",     "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "WMT",   "name": "Walmart",               "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "PG",    "name": "Procter & Gamble",      "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "HD",    "name": "Home Depot",            "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "ABBV",  "name": "AbbVie",                "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "BAC",   "name": "Bank of America",       "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "CVX",   "name": "Chevron",               "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "KO",    "name": "Coca-Cola",             "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "MRK",   "name": "Merck & Co.",           "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "ORCL",  "name": "Oracle",                "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "CRM",   "name": "Salesforce",            "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "TMO",   "name": "Thermo Fisher",         "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "ACN",   "name": "Accenture",             "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "MCD",   "name": "McDonald's",            "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "DIS",   "name": "Walt Disney",           "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "ABT",   "name": "Abbott Laboratories",   "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "WFC",   "name": "Wells Fargo",           "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "DHR",   "name": "Danaher",               "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "VZ",    "name": "Verizon",               "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "IBM",   "name": "IBM",                   "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "PM",    "name": "Philip Morris",         "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "GE",    "name": "GE Aerospace",          "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "CAT",   "name": "Caterpillar",           "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "AXP",   "name": "American Express",      "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "GS",    "name": "Goldman Sachs",         "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "MS",    "name": "Morgan Stanley",        "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "SPGI",  "name": "S&P Global",            "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "BLK",   "name": "BlackRock",             "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "LOW",   "name": "Lowe's",                "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "RTX",   "name": "RTX Corporation",       "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "UNP",   "name": "Union Pacific",         "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "NEE",   "name": "NextEra Energy",        "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "SYK",   "name": "Stryker",               "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "PFE",   "name": "Pfizer",                "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "BA",    "name": "Boeing",                "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "T",     "name": "AT&T",                  "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "COP",   "name": "ConocoPhillips",        "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "UBER",  "name": "Uber Technologies",     "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "LMT",   "name": "Lockheed Martin",       "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "NKE",   "name": "Nike",                  "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "UPS",   "name": "UPS",                   "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "GM",    "name": "General Motors",        "currency": "$", "indices": ["S&P 500"]},
    {"symbol": "F",     "name": "Ford Motor",            "currency": "$", "indices": ["S&P 500"]},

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

    total = len(STOCK_DEFINITIONS)
    for idx, item in enumerate(STOCK_DEFINITIONS, start=1):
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
            print(f"[{idx}/{total}] OK: {symbol} ({price} {item['currency']})")
        except Exception as e:
            print(f"[{idx}/{total}] FEHLER bei {symbol}: {e}")

    output["count"] = len(output["stocks"])

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False)

    print(f"\nFertig! {output['count']} von {total} Aktien in data.json gespeichert.")


if __name__ == "__main__":
    main()
