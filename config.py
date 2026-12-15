"""
Project-wide constants. Every module will be import from here.
if there will be any changes done here then there will be a chnage in a whole project.
"""

from pathlib import Path

# ─── Paths ──────────────────────────────────────────────────────
ROOT_DIR = Path(__file__).parent.resolve()
DATA_RAW = ROOT_DIR / "data" / "raw"
DATA_PROCESSED = ROOT_DIR / "data" / "processed"
PLOTS_DIR = ROOT_DIR / "plots"
REPORTS_DIR = ROOT_DIR / "reports"
CONFIGS_DIR = ROOT_DIR / "configs"

# Automatically create directories
for d in [DATA_RAW, DATA_PROCESSED, PLOTS_DIR, REPORTS_DIR, CONFIGS_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# ─── Location: Islamabad ────────────────────────────────────────
LATITUDE = 33.68
LONGITUDE = 73.04

# ─── Date range ─────────────────────────────────────────────────
START_DATE = "20160101"
END_DATE = "20241231"   # according to the availability of NASA's data

# ─── NASA POWER variables ───────────────────────────────────────
NASA_PARAMS = [
    "ALLSKY_SFC_SW_DWN",   # Solar irradiance (TARGET)
    "T2M",                 # Temperature at 2m
    "RH2M",                # Relative humidity at 2m
    "PS",                  # Surface pressure
    "WS2M",                # Wind speed at 2m
    "PRECTOTCORR",         # Precipitation
]

# ─── Friendly column names ──────────────────────────────────────
COLUMN_MAP = {
    "ALLSKY_SFC_SW_DWN": "irradiance",
    "T2M":               "temp",
    "RH2M":              "humidity",
    "PS":                "pressure",
    "WS2M":              "wind",
    "PRECTOTCORR":       "rain",
}

# ─── NASA missing value flag ────────────────────────────────────
NASA_FILL_VALUE = -999.0

# ─── Random seed (reproducibility) ──────────────────────────────
RANDOM_STATE = 42