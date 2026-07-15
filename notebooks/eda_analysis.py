# %% [markdown]
# # Exploratory Data Analysis — CPCB Air Quality
#
# Open this file in VS Code or JupyterLab with the Jupyter extension to run
# it cell-by-cell (each `# %%` marker is a cell), or convert it with
# `jupytext --to notebook eda_analysis.py`.

# %%
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

sys.path.append(str(Path.cwd().parent / "src"))
from analysis import load_clean, monthly_city_trend, worst_cities  # noqa: E402

# %%
df = load_clean()
df.head()

# %% [markdown]
# ## 1. Overall distribution

# %%
sns.histplot(df[df["pollutant"].str.upper() == "AQI"]["value"], bins=40)
plt.title("Distribution of AQI readings")
plt.xlabel("AQI")
plt.show()

# %% [markdown]
# TODO: What does this distribution tell you about how often cities are in
# "Poor" or worse territory?

# %% [markdown]
# ## 2. City trends over time

# %%
trend = monthly_city_trend(df)
top_cities = worst_cities(df, top_n=5)["city"].tolist()
subset = trend[trend["city"].isin(top_cities)]

plt.figure(figsize=(10, 5))
sns.lineplot(data=subset, x="date", y="avg_aqi", hue="city")
plt.title("Monthly average AQI — 5 worst cities")
plt.show()

# %% [markdown]
# TODO: Describe the trend. Is pollution worsening, seasonal, or improving?
# What's your hypothesis for *why*?

# %% [markdown]
# ## 3. Your own follow-up question
#
# TODO: Pick one question a policymaker or public health official would
# actually ask (e.g. "does weekday traffic correlate with NO2 spikes?"),
# and answer it with the data here.
