# Data folder

Place downloaded CPCB data here.

- `raw/` — exactly what you downloaded, untouched (helps you debug and prove provenance)
- `processed/` — output of `src/clean_data.py`

## Expected raw columns (typical CPCB export)

`city, station, date, pollutant_id, pollutant_min, pollutant_max, pollutant_avg`

Column names vary by source — check what you actually download and adjust `src/clean_data.py`'s `COLUMN_MAP` accordingly. Don't assume the schema above matches exactly; handling that mismatch is itself part of the "messy government data" skill this project is meant to prove.
