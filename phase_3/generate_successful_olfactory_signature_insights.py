from pathlib import Path

import pandas as pd

INPUT_FILE = Path(
    "outputs/tables/successful_olfactory_signature.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/successful_olfactory_signature_insights.md"
)

df = pd.read_csv(INPUT_FILE)

top_signature = df.iloc[0]

top_10_avg_lift = round(
    df.head(10)["lift"].mean(),
    2
)

report = f"""
# Successful Olfactory Signature Insights

## Executive Summary

This analysis identifies the olfactory materials that appear disproportionately often in highly-rated perfumes.

Rather than measuring raw frequency, the analysis measures:

Lift = Presence in Excellent Perfumes / Presence in Market

A lift greater than 1 indicates that a note appears more frequently in highly-rated perfumes than expected.

---

## Insight 1 - Strongest Success Signal

The strongest olfactory success signal identified is:

**{top_signature["note"]}**

Lift:

**{top_signature["lift"]}x**

Occurrences in highly-rated perfumes:

**{int(top_signature["success_count"])}**

Occurrences in the overall market:

**{int(top_signature["market_count"])}**

This note appears significantly more often in highly-rated perfumes than expected.

---

## Insight 2 - The Oud Effect

Several oud varieties appear among the strongest success indicators:

- Assam oud
- Thai oud
- Indian oud
- Cambodian oud
- Laotian oud

These findings reinforce previous analyses showing a strong relationship between oud and consumer appreciation.

---

## Insight 3 - Luxury Raw Materials

Additional high-performing materials include:

- White ambergris
- Grasse jasmine
- Taif rose
- Mysore sandalwood
- Peru balsam

These ingredients are traditionally associated with luxury and niche perfumery.

---

## Insight 4 - Classical Perfumery Advantage

Several historical perfumery materials show strong lift values:

- Civet
- Castoreum
- Opoponax
- Narcissus
- Orris root
- Tolu balm

This suggests that traditional fragrance construction techniques remain highly relevant among top-rated perfumes.

---

## Insight 5 - Differentiation From The Market

The notes with the strongest lift values differ substantially from the most commonly used notes in the market.

Most common notes:

- Musk
- Bergamot
- Sandalwood

Highest lift notes:

- White ambergris
- Oud varieties
- Grasse jasmine
- Animalic materials

This indicates that excellence is associated with specific ingredients rather than simple popularity.

---

## Insight 6 - Elite Ingredient Cluster

The Top 10 notes achieve an average lift of:

**{top_10_avg_lift}x**

This means they appear substantially more often in highly-rated perfumes than in the overall dataset.

---

## Key Conclusion

The perfumes receiving the strongest consumer appreciation are characterized by an increased presence of:

- Oud materials
- Ambergris
- Luxury florals
- Animalic elements
- Classical perfumery ingredients

The results suggest that olfactory complexity, rarity and traditional craftsmanship are strongly associated with perceived fragrance excellence.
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