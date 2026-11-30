from pathlib import Path

from src.utils.loader import load_dataset

df = load_dataset()

report_path = Path(
    "outputs/reports/data_profile_report.md"
)

report_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

rows = df.shape[0]
cols = df.shape[1]

brands = df["brand_name"].nunique()
perfumes = df["perfume_name"].nunique()

release_year_nulls = df["release_year"].isna().sum()
rating_nulls = df["rating"].isna().sum()
concentration_nulls = df["concentration"].isna().sum()

rating_coverage = round(
    (
        (rows - rating_nulls)
        / rows
    ) * 100,
    2
)

report = f"""
# Data Profile Report

## Dataset Overview

| Metric | Value |
|----------|----------|
| Rows | {rows:,} |
| Columns | {cols} |
| Brands | {brands:,} |
| Perfumes | {perfumes:,} |

---

## Data Quality

| Column | Missing Values |
|----------|----------|
| release_year | {release_year_nulls:,} |
| rating | {rating_nulls:,} |
| concentration | {concentration_nulls:,} |

---

## Temporal Coverage

| Metric | Value |
|----------|----------|
| First Year | {int(df['release_year'].min())} |
| Last Year | {int(df['release_year'].max())} |

---

## Rating Coverage

| Metric | Value |
|----------|----------|
| Coverage | {rating_coverage}% |

---

## Notes Structure

Notes columns are stored as NumPy arrays.

This allows direct usage of:

- explode()
- frequency analysis
- note network generation

---

## Key Findings

1. Dataset contains more than 42,000 perfume records.
2. More than 1,400 brands are represented.
3. Historical coverage spans over 300 years.
4. Rating availability exceeds 69%.
5. Concentration data presents significant missing values.
6. Olfactory information is stored in structured array format.
"""

with open(
    report_path,
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

print(
    f"Report generated: {report_path}"
)

##python -m src.phase_0.generate_profile_report