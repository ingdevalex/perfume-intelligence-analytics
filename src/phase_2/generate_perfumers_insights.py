from pathlib import Path

import pandas as pd


INPUT_FILE = Path(
    "outputs/tables/top_perfumers.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/top_perfumers_insights.md"
)

df = pd.read_csv(INPUT_FILE)

top_perfumer = df.iloc[0]

top_5_total = (
    df.head(5)["perfume_count"]
    .sum()
)

report = f"""
# Top Perfumers Insights

## Executive Summary

This analysis identifies the most prolific perfume creators represented in the dataset.

The ranking measures the number of perfumes associated with each perfumer after normalizing collaborative records.

---

## Insight 1 - Most Prolific Perfumer

The most prolific perfumer identified in the dataset is:

**{top_perfumer["perfumer"]}**

with:

**{int(top_perfumer["perfume_count"]):,} perfumes**

associated with their name.

This places them at the top of the creative production ranking.

---

## Insight 2 - Concentration of Creative Output

The five most prolific creators account for:

**{top_5_total:,} perfumes**

within the dataset.

This highlights the importance of a relatively small group of individuals and organizations in fragrance development.

---

## Insight 3 - Industry Legends

The ranking contains several highly influential figures in modern perfumery.

Examples include:

- Alberto Morillas
- Dominique Ropion
- Olivier Cresp
- Francis Kurkdjian
- Thierry Wasser
- Jacques Cavallier-Belletrud

These perfumers have contributed to numerous commercial and luxury fragrances.

---

## Insight 4 - Fragrance Houses Appear As Creators

Some records correspond to fragrance companies rather than individual perfumers.

Examples include:

- Firmenich
- Givaudan
- IFF (International Flavors & Fragrances)

This indicates that the dataset captures both individual and institutional creative contributions.

---

## Insight 5 - Scale And Consistency

Several creators exceed:

**150 perfumes**

within the dataset.

This level of output suggests long-term participation across multiple fragrance brands and market segments.

---

## Key Conclusion

The perfume industry shows a high degree of creative concentration.

A relatively small number of perfumers and fragrance houses appear repeatedly across hundreds of perfume releases, highlighting their influence on modern perfumery.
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
# python -m src.phase_2.generate_perfumers_insights