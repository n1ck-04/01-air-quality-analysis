# National Air Quality Analysis — India (CPCB Data)

## Problem

India's Central Pollution Control Board (CPCB) publishes multi-city air quality data (PM2.5, PM10, NO2, SO2, CO, O3, AQI), but raw government data is messy, inconsistently formatted, and hard to act on. This project cleans and analyzes that data to surface real pollution trends and public health risk patterns across Indian cities.

## Data source

- CPCB Central Control Room for Air Quality (CCR): https://airquality.cpcb.gov.in/
- Historical/bulk data via the National Data & Analytics Platform: https://www.data.gov.in/ (search "air quality" — most datasets are available via a free-registration API)

You need to register for a free API key at data.gov.in (or manually download CSVs from the CPCB CCR portal) before running `download_data.py`. Put the resource ID for the dataset you choose into `.env` (copy `.env.example` — see `src/download_data.py`'s docstring for exact steps).

## Status

- [ ] Data downloaded and validated
- [ ] Cleaning pipeline run
- [ ] EDA complete — trends, city comparisons, correlations documented
- [ ] Dashboard built and screenshotted
- [ ] Results section below filled in with real findings

## Tech stack

Python, pandas, requests, matplotlib/seaborn, Streamlit, pytest

## Repo structure

```
01-air-quality-analysis/
├── data/
│   ├── raw/          # untouched downloaded data (gitignored)
│   ├── processed/    # cleaned data (gitignored, or commit a small sample)
│   └── README.md
├── src/
│   ├── download_data.py
│   ├── clean_data.py
│   └── analysis.py
├── notebooks/
│   └── eda_analysis.py
├── app/
│   └── streamlit_dashboard.py
├── tests/
│   └── test_clean_data.py
├── requirements.txt
└── .gitignore
```

## Setup

```bash
python -m venv venv && source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # fill in your data.gov.in API key / resource ID
python src/download_data.py
python src/clean_data.py
python src/analysis.py
streamlit run app/streamlit_dashboard.py
```

## Results

*(TODO — fill this in once you've run the analysis. Include: which cities have the worst AQI trends, how pollutant levels correlate, and one policy-relevant insight. This section is what an interviewer will actually read — the code just gets you here.)*

## What this demonstrates

- Working with real, messy government data end-to-end (not a Kaggle-cleaned CSV)
- Data cleaning and validation decisions you can defend in an interview
- Trend and comparative analysis with pandas
- A deployed, interactive dashboard — not just a notebook
