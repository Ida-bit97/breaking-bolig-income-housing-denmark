# Breaking Bolig: Income and Housing in Denmark (2020–2024, plus Q2 2026 for housing)

Danes earned 17% more in 2024 than in 2020. Sounds great, until you adjust for inflation. This project looks at what Danes really earn, who earns the most, and what happened to the housing market at the same time.

Team project from the Data Analytics course at ReDI School of Digital Integration (Aarhus, Fall 2026). We presented it as a TV news show, "Breaking Bolig".

![Dashboard overview](images/daria_income_categories.png)

## Questions

1. How much did incomes really grow after inflation?
2. What explains income differences: education, sex or where you live?
3. How did home sales change in 2020–2024, by property type and region?
4. Which regions stand out once you adjust for size?
5. Are house prices moving faster than incomes again?

## Data

- Source: Statistics Denmark (StatBank), provided as a case by the ReDI School instructors
  - Income: average income by education, sex and municipality (annual)
  - Property: home sales, average prices and price index by region and property type (quarterly)
- Coverage: 4.9 million income recipients, 5 regions, 98 municipalities, 2020–2024, plus Q2 2026 for housing (2025 and Q1 2026 are not in the housing data)
- Cleaned in Python, aggregated to region × year before joining, modelled and visualised in Power BI
- Cleaning decisions are summarised in `data-preprocessing/Income_Property_Key_Data_Cleaning_Findings.pdf`. The cleaning was done in several notebooks and logs that are not included in this repository.

## Key findings

- **Richer on paper, not in the shopping basket.** Average income went up 17.2% (2020→2024), but only about 2% after inflation. In 2022, real income was 4% below 2020 (it fell 7% in that one year).
- **Education accounts for most of the variation in group income.** Across groups defined by education, sex and municipality, the three together explain 89% of the variation in average income (R² = 0.89): education about 66%, sex 12%, municipality 10%. This is about group averages, not individuals, and it's descriptive, not causal.
- **Women earn 22–30% less than men at every education level.**
- **The housing market froze.** Sales fell 59% from the peak in Q1 2021 to Q4 2022 and were still below 2020 levels in 2024. Prices stayed up (nominal prices, not adjusted for inflation).
- **Adjust for size and the ranking flips.** Hovedstaden has the highest income but the fewest house sales per 1,000 income recipients.
- **Prices are moving again.** By Q2 2026, houses were 13% and flats 26% above the 2024 average. There's no income data after 2024 yet, so this is a warning light, not a verdict.

## Data quality decisions

- Weighted averages, never averages of averages
- Real kroner (2020 prices, CPI-adjusted) next to nominal
- Missing is not zero: flat sales for Sjælland and Syddanmark aren't published, so we left them out instead of filling them in as 0
- Outliers flagged, not deleted. One group in Billund (men, bachelor, 2023) averaged 7.6M kr. and alone lifted Syddanmark's 2023 income growth from 6.7% to 8.0%. Five such rows are flagged and kept out of rankings.
- 25 data points at region level, so we describe and don't claim causes

## Team and roles

Team of 5.

| Role | People |
|---|---|
| Data cleaning | Daria Iverova, [Diana Carrero Damskov](https://www.linkedin.com/in/diana-carrero-damskov-6a85b5b4/) |
| Analysis & dashboards (Power BI) | [Daria Ivchenko](https://github.com/Ida-bit97) (Income, Income categories and Housing Market pages), [Sunita Palubanjar](https://www.linkedin.com/in/sunitapalubanjar/) · [GitHub](https://github.com/sunitapalubanjar) (Housing Activity and Regions pages) |
| Presentation & storytelling | [Rasha Matta](https://www.linkedin.com/in/rasha-matta-948114209/) |

We discussed every part of the work together and agreed on the details as a team, so the analysis and the story are shared decisions, not separate pieces.

## My contribution (Daria Ivchenko)

- Built three pages of the Power BI dashboard (`powerbi-analysis/dashboard_daria.pbix`), including the DAX measures and slicers
  - Income: nominal vs real income growth, real income by region over time, average income by region, and a municipality view with outliers excluded
  - Income categories: income by education and sex, income map by municipality, the regression result, and the ratio cards (education ratio, women vs men)
  - Housing Market: sales over time (with the 2025 data gap shown instead of hidden), sales index by property type (2020 = 100), peak-to-low fall by region, and prices vs sales with a property-type and region slicer
- Ran the weighted regression that splits income differences between education, sex and municipality (`python-analysis/income_regression.py`)
- Wrote the analysis document for these sections (visuals, filters, conclusions and caveats)
- Revised and adjusted the slides for my part of the story (slides 6–12: income and housing). The deck was prepared by Rasha Matta.

## Repository structure

```
breaking-bolig/
├── README.md
├── data/                 # final cleaned income and property datasets
├── data-preprocessing/   # data cleaning findings (two authors)
├── python-analysis/      # income regression, data prep for the sales charts
├── powerbi-analysis/     # two dashboards (.pbix): Daria (3 pages), Sunita (2 pages)
├── images/               # screenshots of both dashboards
└── presentation/         # final deck (PDF and PPTX)
```

To reproduce the Python results, run the scripts from the repo root (they read from `data/`):

```
pip install pandas statsmodels
python python-analysis/income_regression.py
python python-analysis/sales_per_quarter_prep.py
```

## Tools

Python (pandas, NumPy, statsmodels), Power BI (DAX, Power Query), Statistics Denmark StatBank

## Next steps

1. **More factors in the regression.** Add age and sector, and country of origin or recognised foreign qualifications (the "Education not stated" group is 5.7% of income recipients and grew 30% since 2020). Age matters most: it is linked to both education and income, so part of the education share may really be age. This would explain income differences better and move us towards prediction. Predictions for individuals would also need individual-level data, because our model uses group averages.
2. **More data on all property types.** Flat sales are missing for 2 of 5 regions (Sjælland and Syddanmark) and flat prices for 4 of 5 (only Hovedstaden has them). Weekend cottage prices are not available at all. Houses-only comparisons undercount Hovedstaden, where flats matter as much as houses.
3. **Prices for 2025 and 2026.** The housing data has a gap from 2025 to Q1 2026, and Q2 2026 is only available for All Denmark. Filling it, together with 2025 income data, would give a more accurate picture of price dynamics and allow a regional price index and a price-to-income ratio.
4. **Investigate outliers further, over more years (also before 2020).** Billund looks like a one-off spike (756K in 2022, 7.6M in 2023, 1.0M in 2024). Vejen looks like a lasting jump (about 2.5–2.7M across about 2,800 women). To find out what is going on: follow each group over time, ask Statistics Denmark whether one-off capital income is included, compare regions with medians with and without outliers, and set a minimum group size before ranking small places like Læsø.
