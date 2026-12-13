from pathlib import Path


OUTPUT_FILE = Path(
    "outputs/insights/rating_vs_review_count_insights.md"
)

CORRELATION = 0.0897

report = f"""
# Rating vs Popularity Insights

## Executive Summary

This analysis evaluates the relationship between consumer ratings and review volume.

The goal is to determine whether highly discussed perfumes also tend to receive higher ratings.

---

## Insight 1 - Weak Relationship

The observed correlation between:

- Rating
- Review Count

is:

**{CORRELATION:.4f}**

This value is very close to zero.

The data suggests that there is little linear relationship between popularity and consumer appreciation.

---

## Insight 2 - Popularity Does Not Guarantee Quality

Many perfumes accumulate a large number of reviews without necessarily achieving exceptional ratings.

High visibility alone does not appear to drive stronger consumer evaluations.

---

## Insight 3 - Highly Rated Perfumes Are Not Always Popular

Several perfumes with excellent ratings are not among the most reviewed fragrances.

This suggests that niche and enthusiast communities can strongly appreciate products that remain relatively unknown to the broader market.

---

## Insight 4 - Two Different Dimensions

The findings indicate that:

- Popularity measures attention.
- Ratings measure perceived quality.

These dimensions should be analyzed separately when evaluating perfume performance.

---

## Insight 5 - Market Implications

Brands may achieve strong visibility through distribution, marketing or market presence.

However, consumer appreciation appears to depend on additional factors beyond popularity alone.

---

## Key Conclusion

Consumer satisfaction and consumer attention appear to be largely independent within the analyzed dataset.

The low correlation suggests that the most discussed perfumes are not necessarily the most appreciated, and that highly rated fragrances can emerge from both mainstream and niche segments.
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

# python -m src.phase_2.generate_rating_popularity_insights