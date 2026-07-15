import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))
from clean_data import categorize_aqi, clean  # noqa: E402


def test_categorize_aqi_boundaries():
    assert categorize_aqi(0) == "Good"
    assert categorize_aqi(50) == "Good"
    assert categorize_aqi(51) == "Satisfactory"
    assert categorize_aqi(250) == "Poor"
    assert categorize_aqi(999) == "Severe"


def test_categorize_aqi_nan():
    assert categorize_aqi(float("nan")) == "Unknown"


def test_clean_drops_missing_rows():
    df = pd.DataFrame(
        {
            "city": ["Delhi", None, "Mumbai"],
            "date": ["2024-01-01", "2024-01-02", "2024-01-03"],
            "pollutant_id": ["AQI", "AQI", "AQI"],
            "pollutant_avg": [180, 200, None],
        }
    )
    cleaned = clean(df)
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["city"] == "Delhi"
