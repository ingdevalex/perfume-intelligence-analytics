from pathlib import Path

import pandas as pd

INPUT_FILE = Path(
    "outputs/tables/brand_ratings.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/brand_ratings_insights.md"
)

df = pd.read_csv(INPUT_FILE)

top_brand = df.iloc[0]

niche_brands = [
    "Henry Jacques",
    "Roja Parfums",
    "Amouage",
    "Clive Christian",
    "Ensar Oud / Oriscent"
]

present_niche_brands = [
    brand
    for brand in niche_brands
    if brand in df["brand_name"].values
]

report = f"""
# Brand Ratings Insights

## Executive Summary

This analysis evaluates the highest-rated perfume brands after applying a minimum confidence threshold.

Only brands with at least:

20 perfumes

were included in the ranking.

---

## Insight 1 - Highest Rated Brand

The highest-rated brand identified in the dataset is:

**{top_brand["brand_name"]}**

Average rating:

**{top_brand["average_rating"]}**

Evaluated across:

**{int(top_brand["perfume_count"])} perfumes**

This suggests a high level of consistency rather than success driven by a small number of products.

---

## Insight 2 - Niche Perfumery Dominance

The ranking is strongly dominated by niche and luxury perfume houses.

Examples include:

{chr(10).join(f"- {brand}" for brand in present_niche_brands)}

This suggests that smaller specialized brands often receive stronger consumer appreciation than mass-market competitors.

---

## Insight 3 - Quality vs Market Size

Brands that dominated the market by volume during Phase 1 do not dominate this ranking.

Examples:

- Zara
- Avon
- Bath & Body Works

This indicates that market presence and consumer appreciation are not necessarily correlated.

---

## Insight 4 - Historical Perfumery Remains Competitive

Several historical perfume houses remain highly rated despite competing in a modern market.

Examples include:

- Chanel
- Guerlain
- Balenciaga
- Jean Patou

This demonstrates the long-term relevance of established fragrance traditions.

---

## Insight 5 - Guerlain Stands Out

Guerlain appears repeatedly throughout the project findings.

The brand ranks highly in:

- Market presence
- Top rated perfumes
- Brand rating performance

This makes Guerlain one of the strongest candidates for future consistency analysis.

---

## Key Conclusion

Consumer appreciation appears to favor niche, luxury and historically respected perfume houses.

The results suggest that perceived quality and market scale often follow different patterns within the perfume industry.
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

##python -m src.phase_2.generate_brand_ratings_insights