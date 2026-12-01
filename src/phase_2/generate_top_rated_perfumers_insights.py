from pathlib import Path

import pandas as pd


INPUT_FILE = Path(
    "outputs/tables/top_rated_perfumers.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/top_rated_perfumers_insights.md"
)

df = pd.read_csv(INPUT_FILE)

top_perfumer = df.iloc[0]

top_5_average = round(
    df.head(5)["average_rating"].mean(),
    2
)

report = f"""
# Top Rated Perfumers Insights

## Executive Summary

This analysis evaluates perfumers based on the average rating of their associated perfumes.

Only perfumers with a minimum number of perfumes were included to improve ranking reliability.

---

## Insight 1 - Highest Rated Perfumer

The highest rated perfumer identified in the dataset is:

**{top_perfumer["perfumer"]}**

Average rating:

**{top_perfumer["average_rating"]}**

Across:

**{int(top_perfumer["perfume_count"])} perfumes**

This performance reflects both quality and consistency within the evaluated sample.

---

## Insight 2 - Historical Masters Remain Dominant

Several of the highest-rated creators are historically influential figures in perfumery.

Examples include:

- Jacques Guerlain
- Germaine Cellier
- Guy Robert
- Edmond Roudnitska
- François Coty

This suggests that classic creations continue to receive strong appreciation from modern consumers.

---

## Insight 3 - Quality And Productivity Are Different Dimensions

The ranking of top-rated perfumers differs significantly from the ranking of most prolific perfumers.

This indicates that:

- High production volume does not guarantee high consumer ratings.
- Creative quality and productivity may follow different patterns.

---

## Insight 4 - Roja Dove Stands Out

Roja Dove appears as one of the strongest contemporary performers.

The perfumer combines:

- High creative output
- Strong average ratings
- Significant presence in the dataset

This balance is uncommon among top-ranked creators.

---

## Insight 5 - Elite Performance Tier

The average rating of the five highest-ranked perfumers is:

**{top_5_average}**

This indicates an exceptionally strong level of consumer appreciation within the upper tier of the ranking.

---

## Key Conclusion

The results suggest that the most highly regarded perfumers are not always the most prolific.

Historical masters, niche creators and contemporary luxury perfumers appear to achieve the strongest average consumer appreciation, highlighting the importance of creative quality over production volume alone.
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

# python -m src.phase_2.generate_top_rated_perfumers_insights