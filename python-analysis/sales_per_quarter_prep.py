"""
Prepares sales_per_quarter_denmark.csv for the Power BI line chart (analysis doc, section 3.1).

Every quarter from 2020Q1 to 2026Q2 is kept. The 5 quarters of 2025 - Q1 2026 stay empty
(no data), so the gap is visible in the chart instead of being filled in.

Run from the repo root:  python python-analysis/sales_per_quarter_prep.py
"""
import pandas as pd

sales = pd.read_csv("data/property_sales_merged_2020_2024.csv")
later = pd.read_csv("data/property_sales_cleaned.csv")  # has the 2026Q2 point (after_gap)

cols = ["period", "property_category", "number_of_sales"]
dk = pd.concat([
    sales[sales["area"] == "All Denmark"][cols],
    later[(later["area"] == "All Denmark") & (later["after_gap"])][cols],
])
dk["quarter_start"] = pd.PeriodIndex(dk["period"], freq="Q").to_timestamp()

all_quarters = pd.date_range("2020-01-01", "2026-04-01", freq="QS")
full = (
    dk.set_index(["property_category", "quarter_start"])["number_of_sales"]
    .unstack("property_category")
    .reindex(all_quarters)
)
full["All types"] = full.sum(axis=1, min_count=1)
full.index.name = "quarter_start"
full.reset_index().to_csv("data/sales_per_quarter_denmark.csv", index=False)
print(full.reset_index().tail(8))
