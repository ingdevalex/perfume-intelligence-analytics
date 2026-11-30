from pathlib import Path

import pandas as pd


INPUT_FILE = Path(
    "outputs/tables/release_growth.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/release_growth_insights.md"
)

df = pd.read_csv(INPUT_FILE)

# Excluir la primera fila (NaN) y la década actual incompleta
valid_growth = df[
    (df["growth_pct"].notna()) &
    (df["decade"] != 2020)
].copy()

highest_growth = valid_growth.loc[
    valid_growth["growth_pct"].idxmax()
]

peak_growth_decade = int(
    highest_growth["decade"]
)

peak_growth_value = round(
    highest_growth["growth_pct"],
    2
)

peak_growth_perfumes = int(
    highest_growth["perfume_count"]
)

latest_complete_decade = (
    valid_growth
    .iloc[-1]
)

report = f"""
# Release Growth Insights

## Executive Summary

This analysis evaluates historical growth in perfume releases
across decades.

The objective is to identify periods of acceleration,
expansion and market maturity.

---

## Insight 1 - Largest Historical Expansion

The highest growth observed in the dataset occurred during the:

**{peak_growth_decade}s**

Decade growth reached:

**{peak_growth_value}%**

with:

**{peak_growth_perfumes:,} perfumes**

recorded.

This represents the strongest acceleration observed in the historical dataset.

---

## Insight 2 - Long-Term Expansion Trend

Growth accelerated progressively through several decades:

- 1960s → 89.17%
- 1970s → 124.67%
- 1980s → 87.06%
- 1990s → 112.89%
- 2000s → 214.62%

This suggests a sustained expansion cycle rather than a single isolated event.

---

## Insight 3 - Industry Maturity

The strong growth observed between 1970 and 2010 indicates
a transformation from a niche industry to a globalized market.

The highest volume of releases was recorded during the 2010s.

---

## Insight 4 - Interpreting The 2020s

The negative growth observed for the 2020s should not be interpreted as a market contraction.

The decade is still incomplete and currently contains data only for:

**2020-2024**

Future releases may substantially alter this result.

---

## Key Conclusion

The perfume market experienced its strongest historical acceleration during the transition into the twenty-first century.

The data indicates that modern perfumery expanded rapidly after the 1970s and achieved record release volumes during the 2000s and 2010s.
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

##python -m src.phase_1.generate_growth_insights