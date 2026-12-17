"""
Which factor explains most of the income differences? (analysis doc, section 2.2)

Weighted least squares (WLS) on group averages, weights = number of people.
Predictors: education, sex, municipality. The share of each factor comes from
Type II sums of squares. Describes association between group averages, not causes.

Run from the repo root:  python python-analysis/income_regression.py
"""
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

income = pd.read_csv("data/income_cleaned_2020_2024.csv")

# 2024, municipality level, outlier rows excluded
# (98 municipalities x 7 education levels x 2 sexes = 1,372 rows, minus 2 outlier rows = 1,370)
df = income[
    (income["area_level"] == "municipality")
    & (income["year"] == 2024)
    & (~income["is_outlier"])
]

model = smf.wls(
    "avg_income_recipients_dkk ~ C(education) + C(sex) + C(area)",
    data=df,
    weights=df["people_count"],
).fit()

anova = sm.stats.anova_lm(model, typ=2)
anova["share_%"] = (anova["sum_sq"] / anova["sum_sq"].sum() * 100).round(1)

print(f"Rows used: {len(df)}")
print(f"R-squared: {model.rsquared:.3f} (adjusted {model.rsquared_adj:.3f})")
print(anova[["sum_sq", "share_%"]])
