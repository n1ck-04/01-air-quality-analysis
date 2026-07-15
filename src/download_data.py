"""
Download CPCB air quality data via the data.gov.in API.

Before running:
1. Register for a free API key at https://www.data.gov.in/
   (top-right "Sign In" -> generate API key)
2. Search data.gov.in for a CPCB air quality dataset (e.g. "Real Time Air
   Quality Index" or "Air Quality Data" for CPCB), and copy its resource ID
   from the dataset's API page.
3. Put both values into .env (see .env.example).

If the API route doesn't have the historical range you need, CPCB's CCR
portal (https://airquality.cpcb.gov.in/) also allows manual CSV export for
specific date ranges/stations -- drop those files directly into data/raw/
instead of using this script.
"""

import os
import sys
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DATA_GOV_IN_API_KEY")
RESOURCE_ID = os.getenv("CPCB_RESOURCE_ID")
BASE_URL = "https://api.data.gov.in/resource/{resource_id}"

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def fetch_page(offset: int, limit: int = 1000) -> dict:
    if not API_KEY or not RESOURCE_ID:
        raise SystemExit(
            "Missing DATA_GOV_IN_API_KEY or CPCB_RESOURCE_ID in .env. "
            "See the docstring at the top of this file for how to get them."
        )
    url = BASE_URL.format(resource_id=RESOURCE_ID)
    params = {
        "api-key": API_KEY,
        "format": "json",
        "offset": offset,
        "limit": limit,
    }
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json()


def download_all(max_records: int = 20000) -> pd.DataFrame:
    records = []
    offset = 0
    limit = 1000
    while offset < max_records:
        page = fetch_page(offset, limit)
        batch = page.get("records", [])
        if not batch:
            break
        records.extend(batch)
        offset += limit
        print(f"Fetched {len(records)} records so far...")
    return pd.DataFrame(records)


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    df = download_all()
    if df.empty:
        print(
            "No records downloaded via API. If this dataset doesn't support "
            "bulk API access, manually export CSVs from "
            "https://airquality.cpcb.gov.in/ and place them in data/raw/ instead."
        )
        sys.exit(1)
    out_path = RAW_DIR / "cpcb_air_quality_raw.csv"
    df.to_csv(out_path, index=False)
    print(f"Saved {len(df)} rows to {out_path}")


if __name__ == "__main__":
    main()
