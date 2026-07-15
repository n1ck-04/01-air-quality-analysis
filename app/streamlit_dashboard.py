"""
Interactive dashboard for CPCB air quality data.

Run with: streamlit run app/streamlit_dashboard.py
"""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))
from analysis import load_clean  # noqa: E402

st.set_page_config(page_title="India Air Quality Dashboard", layout="wide")
st.title("National Air Quality Dashboard — India (CPCB Data)")

try:
    df = load_clean()
except FileNotFoundError as e:
    st.error(str(e))
    st.stop()

cities = sorted(df["city"].dropna().unique())
pollutants = sorted(df["pollutant"].dropna().unique())

col1, col2, col3 = st.columns(3)
with col1:
    selected_cities = st.multiselect("Cities", cities, default=cities[:5])
with col2:
    default_idx = pollutants.index("AQI") if "AQI" in pollutants else 0
    selected_pollutant = st.selectbox("Pollutant", pollutants, index=default_idx)
with col3:
    date_range = st.date_input("Date range", value=(df["date"].min(), df["date"].max()))

filtered = df[
    (df["city"].isin(selected_cities))
    & (df["pollutant"] == selected_pollutant)
    & (df["date"] >= pd.Timestamp(date_range[0]))
    & (df["date"] <= pd.Timestamp(date_range[1]))
]

avg_val = f"{filtered['value'].mean():.1f}" if not filtered.empty else "N/A"
st.metric(f"Average {selected_pollutant}", avg_val)

st.subheader(f"{selected_pollutant} over time")
pivot = filtered.pivot_table(index="date", columns="city", values="value", aggfunc="mean")
st.line_chart(pivot)

st.subheader("City comparison (average)")
city_avg = filtered.groupby("city")["value"].mean().sort_values(ascending=False)
st.bar_chart(city_avg)

st.subheader("Raw data")
st.dataframe(filtered)

# TODO: add an AQI-category KPI breakdown (Good/Satisfactory/Moderate/Poor/etc.)
# once you're comfortable with the base dashboard -- that's a natural talking
# point for "how did you make this useful for a non-technical stakeholder?"
