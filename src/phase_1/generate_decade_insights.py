from pathlib import Path

import pandas as pd


INPUT_FILE = Path(
    "outputs/tables/perfumes_by_decade.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/perfumes_by_decade_insights.md"
)

df = pd.read_csv(INPUT_FILE)

top_decade = df.loc[
    df["perfume_count"].idxmax()
]

modern_total = (
    df[df["decade"] >= 2000]
    ["perfume_count"]
    .sum()
)

historical_total = (
    df["perfume_count"]
    .sum()
)

modern_share = round(
    (modern_total / historical_total) * 100,
    2
)

report = f"""
# Perfumes by Decade Insights

## Executive Summary

The historical analysis spans more than three centuries of perfume releases.

The dataset contains release information from:

**1709 to 2024**

---

## Insight 1 - Early Perfumery

From the 1700s through the late 1800s, the number of recorded perfumes remained extremely low.

This period represents artisanal and pre-industrial perfumery.

---

## Insight 2 - Industrial Growth

The first significant expansion appears during the twentieth century.

Growth accelerates steadily between:

- 1900s
- 1960s
- 1970s
- 1980s

indicating the transition toward large-scale commercial perfumery.

---

## Insight 3 - Modern Expansion

The strongest growth occurs after the year 2000.

The 2000s and 2010s represent the largest concentration of perfumes in the dataset.

---

## Insight 4 - Peak Decade

The most represented decade is:

**{int(top_decade['decade'])}s**

with:

**{top_decade['perfume_count']:,} perfumes**

recorded.

---

## Insight 5 - Twenty-First Century Dominance

Perfumes released from 2000 onward account for:

**{modern_total:,} perfumes**

representing:

**{modern_share}%**

of all records with release year information.

This confirms that the dataset is heavily concentrated in modern perfumery.

---

## Key Conclusion

The perfume industry experienced a dramatic expansion during the late twentieth century and reached its highest observed activity during the twenty-first century.

The dataset suggests that modern perfumery represents the dominant share of recorded releases.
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

##python -m src.phase_1.generate_decade_insights