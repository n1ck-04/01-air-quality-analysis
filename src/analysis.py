"""
Trend and comparative analysis on cleaned CPCB air quality data.

Fill in the TODOs with your own interpretation -- the numbers this script
produces are the raw material; the insight is yours to write.
"""

from pathlib import Path

import pandas as pd

PROCESSED_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"


def load_clean() -> pd.DataFrame:
    path = PROCESSED_DIR / "cpcb_air_quality_clean.csv"
    if not path.exists():
        raise FileNotFoundError("Run clean_data.py first.")
    return pd.read_csv(path, parse_dates=["date"])


def monthly_city_trend(df: pd.DataFrame, pollutant: str = "AQI") -> pd.DataFrame:
    subset = df[df["pollutant"].str.upper() == pollutant.upper()]
    subset = subset.set_index("date")
    return (
        subset.groupby("city")["value"]
        .resample("ME")
        .mean()
        .reset_index()
        .rename(columns={"value": f"avg_{pollutant.lower()}"})
    )


def worst_cities(df: pd.DataFrame, pollutant: str = "AQI", top_n: int = 10) -> pd.DataFrame:
    subset = df[df["pollutant"].str.upper() == pollutant.upper()]
    return (
        subset.groupby("city")["value"]
        .mean()
        .sort_values(ascending=False)
        .head(top_n)
        .reset_index()
        .rename(columns={"value": f"avg_{pollutant.lower()}"})
    )


def exceedance_days(df: pd.DataFrame, pollutant: str = "AQI", threshold: float = 200) -> pd.DataFrame:
    """Count days each city exceeded a given AQI/pollutant threshold ('Poor' or worse)."""
    subset = df[df["pollutant"].str.upper() == pollutant.upper()]
    exceeded = subset[subset["value"] > threshold]
    return (
        exceeded.groupby("city")
        .size()
        .sort_values(ascending=False)
        .reset_index(name="days_exceeding_threshold")
    )


def pollutant_correlation(df: pd.DataFrame) -> pd.DataFrame:
    pivot = df.pivot_table(index=["city", "date"], columns="pollutant", values="value")
    return pivot.corr()


def main():
    df = load_clean()

    trend = monthly_city_trend(df)
    trend.to_csv(PROCESSED_DIR / "monthly_city_trend.csv", index=False)

    worst = worst_cities(df)
    worst.to_csv(PROCESSED_DIR / "worst_cities.csv", index=False)
    print("Worst AQI cities (avg):")
    print(worst)

    exceed = exceedance_days(df)
    exceed.to_csv(PROCESSED_DIR / "exceedance_days.csv", index=False)

    corr = pollutant_correlation(df)
    corr.to_csv(PROCESSED_DIR / "pollutant_correlation.csv")

    # TODO: Which city surprised you most, and why might that be
    # (geography, industry, seasonal burning, traffic density)?
    # TODO: Which pollutants move together, and what does that suggest
    # about shared sources (e.g. vehicular vs. industrial)?
    # TODO: Is there a seasonal pattern (winter inversion, stubble burning
    # season, monsoon washout)? Write it up in the README results section.


if __name__ == "__main__":
    main()
