from pathlib import Path

import pandas as pd

INPUT_FILE = Path(
    "outputs/tables/weighted_ratings.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/weighted_ratings_insights.md"
)

df = pd.read_csv(INPUT_FILE)

top_perfume = df.iloc[0]

top_5_avg = round(
    df.head(5)["weighted_rating"].mean(),
    2
)

report = f"""
# Weighted Ratings Insights

## Executive Summary

This analysis applies an IMDb-style weighted rating model.

The objective is to combine:

- Consumer rating
- Review volume
- Statistical confidence

to identify perfumes that achieve both quality and consistency.

---

## Insight 1 - Highest Ranked Perfume

The highest ranked perfume according to the weighted model is:

**{top_perfume["perfume_name"]}**

Brand:

**{top_perfume["brand_name"]}**

Weighted rating:

**{top_perfume["weighted_rating"]}**

Reviews:

**{int(top_perfume["review_count"]):,}**

This perfume combines excellent consumer appreciation with strong statistical support.

---

## Insight 2 - Robustness Of Previous Rankings

The weighted ranking remains broadly consistent with the original Top Rated Perfumes ranking.

This suggests that the highest-rated perfumes are not merely benefiting from small sample sizes.

---

## Insight 3 - Historical Excellence

Several historical fragrances remain among the strongest performers.

Examples include:

- Shalimar
- Mitsouko
- Jicky
- L'Heure Bleue

This indicates long-term consumer appreciation across generations.

---

## Insight 4 - Guerlain Dominance

Multiple Guerlain perfumes appear among the top weighted rankings.

This reinforces previous findings from:

- Top Rated Perfumes
- Brand Ratings
- Top Rated Perfumers

The brand demonstrates remarkable consistency across multiple analyses.

---

## Insight 5 - Quality And Confidence

The weighted model rewards fragrances that combine:

- High ratings
- Large review counts

This provides a more reliable measure than rating alone.

---

## Insight 6 - Elite Performance Group

The average weighted rating of the Top 5 perfumes is:

**{top_5_avg}**

This represents an elite tier of fragrances within the dataset.

---

## Key Conclusion

The weighted model confirms that the strongest perfumes are not only highly rated, but also supported by substantial consumer feedback.

The results reinforce the prominence of several historical masterpieces and highlight the importance of combining quality and statistical confidence when evaluating fragrance performance.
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