"""
Clean and standardize raw CPCB air quality data.

Raw exports vary in column naming depending on source (API vs CCR manual
export). Adjust COLUMN_MAP below once you've inspected your actual raw file.
"""

from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
PROCESSED_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"

# TODO: update this to match the actual column names in your downloaded file.
COLUMN_MAP = {
    "city": "city",
    "station": "station",
    "date": "date",
    "pollutant_id": "pollutant",
    "pollutant_avg": "value",
}

# CPCB AQI category breakpoints (per CPCB's National AQI standard)
AQI_CATEGORIES = [
    (0, 50, "Good"),
    (51, 100, "Satisfactory"),
    (101, 200, "Moderate"),
    (201, 300, "Poor"),
    (301, 400, "Very Poor"),
    (401, 500, "Severe"),
]


def categorize_aqi(value: float) -> str:
    if pd.isna(value):
        return "Unknown"
    for low, high, label in AQI_CATEGORIES:
        if low <= value <= high:
            return label
    return "Severe" if value > 500 else "Unknown"


def load_raw() -> pd.DataFrame:
    files = list(RAW_DIR.glob("*.csv"))
    if not files:
        raise FileNotFoundError(
            f"No CSV files found in {RAW_DIR}. Run download_data.py first, "
            "or drop manually-exported CPCB CSVs there."
        )
    frames = [pd.read_csv(f) for f in files]
    return pd.concat(frames, ignore_index=True)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns={k: v for k, v in COLUMN_MAP.items() if k in df.columns})

    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    if "value" in df.columns:
        df["value"] = pd.to_numeric(df["value"], errors="coerce")

    before = len(df)
    df = df.dropna(subset=[c for c in ["city", "date", "value"] if c in df.columns])
    after = len(df)
    print(f"Dropped {before - after} rows with missing city/date/value")

    df = df.drop_duplicates()

    if "pollutant" in df.columns and "value" in df.columns and df["pollutant"].dtype == object:
        aqi_rows = df[df["pollutant"].str.upper() == "AQI"]
        if not aqi_rows.empty:
            df.loc[aqi_rows.index, "aqi_category"] = aqi_rows["value"].apply(categorize_aqi)

    return df


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df = load_raw()
    cleaned = clean(df)
    out_path = PROCESSED_DIR / "cpcb_air_quality_clean.csv"
    cleaned.to_csv(out_path, index=False)
    print(f"Saved {len(cleaned)} cleaned rows to {out_path}")


if __name__ == "__main__":
    main()
