from pathlib import Path

import pandas as pd


TOP_BRANDS_FILE = Path(
    "outputs/tables/top_brands.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/phase_1_insights.md"
)

df = pd.read_csv(
    TOP_BRANDS_FILE
)

top_brand = df.iloc[0]
top_3_total = df.head(3)["count"].sum()
top_10_total = df["count"].sum()

report = f"""
# Phase 1 - Market & Brand Intelligence

## Executive Summary

The dataset contains information for more than 42,000 perfumes
distributed across 1,408 brands.

---

## Insight 1

The brand with the highest representation is:

**{top_brand['brand_name']}**

with:

**{top_brand['count']} perfumes**

registered in the dataset.

---

## Insight 2

The three most represented brands are:

1. Zara
2. Avon
3. Bath & Body Works

Together they account for:

**{top_3_total:,} perfumes**

within the analyzed sample.

---

## Insight 3

The Top 10 brands account for:

**{top_10_total:,} perfumes**

within the ranking generated in this phase.

---

## Insight 4

The ranking includes a mix of:

- Retail brands
- Designer brands
- Middle Eastern brands
- Historical perfume houses

indicating broad market coverage.

---

## Next Analysis

The next stage will study:

- Historical evolution of launches
- Release year dynamics
- Market growth through time
"""

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

print(
    f"Insights generated: {OUTPUT_FILE}"
)