from pathlib import Path

import pandas as pd

TOP_NOTES_FILE = Path(
    "outputs/tables/top_notes.csv"
)

TOP_ACCORDS_FILE = Path(
    "outputs/tables/top_accords.csv"
)

BEST_NOTES_FILE = Path(
    "outputs/tables/best_rated_notes.csv"
)

BEST_ACCORDS_FILE = Path(
    "outputs/tables/best_rated_accords.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/olfactory_intelligence_insights.md"
)

top_notes = pd.read_csv(TOP_NOTES_FILE)
top_accords = pd.read_csv(TOP_ACCORDS_FILE)
best_notes = pd.read_csv(BEST_NOTES_FILE)
best_accords = pd.read_csv(BEST_ACCORDS_FILE)

report = f"""
# Olfactory Intelligence Insights

## Executive Summary

This analysis investigates the olfactory structure of more than 42,000 perfumes.

The objective is to identify:

- The most common notes
- The most common accords
- The notes linked to highly rated perfumes
- The accords associated with consumer appreciation

---

## Insight 1 - Most Common Notes

The three most frequently used notes are:

- {top_notes.iloc[0]["note"]} ({top_notes.iloc[0]["frequency"]:,})
- {top_notes.iloc[1]["note"]} ({top_notes.iloc[1]["frequency"]:,})
- {top_notes.iloc[2]["note"]} ({top_notes.iloc[2]["frequency"]:,})

These notes form part of the structural foundation of modern perfumery.

---

## Insight 2 - Market Olfactory DNA

The most common accords are:

- {top_accords.iloc[0]["accord"]}
- {top_accords.iloc[1]["accord"]}
- {top_accords.iloc[2]["accord"]}
- {top_accords.iloc[3]["accord"]}
- {top_accords.iloc[4]["accord"]}

These accords define the dominant olfactory styles found across the dataset.

---

## Insight 3 - Highest Rated Notes

The highest-rated notes include:

- {best_notes.iloc[0]["note"]}
- {best_notes.iloc[1]["note"]}
- {best_notes.iloc[2]["note"]}
- {best_notes.iloc[3]["note"]}
- {best_notes.iloc[4]["note"]}

A significant proportion of these notes are associated with oud, ambergris, frankincense and other premium raw materials.

---

## Insight 4 - Oud Dominance

Multiple oud varieties appear among the highest-rated notes:

- Papua oud
- Chinese oud
- Assam oud
- Thai oud
- Indian oud
- Cambodian oud

This suggests a strong relationship between oud-based compositions and consumer appreciation.

---

## Insight 5 - Best Rated Accords

The highest-rated accords are:

- {best_accords.iloc[0]["accord"]}
- {best_accords.iloc[1]["accord"]}
- {best_accords.iloc[2]["accord"]}
- {best_accords.iloc[3]["accord"]}
- {best_accords.iloc[4]["accord"]}

These accords are generally associated with complex, mature and highly structured fragrances.

---

## Insight 6 - Frequency Is Not Quality

The accords most frequently produced by the market are not the same accords that achieve the highest ratings.

Examples:

High Frequency:
- Floral
- Sweet
- Fresh

High Rating:
- Chypre
- Animal
- Resinous
- Leathery
- Oriental

This indicates that consumer appreciation often differs from mainstream production patterns.

---

## Insight 7 - Modern Market vs Expert Appreciation

The dataset suggests two parallel realities:

Market Production:
- Floral
- Sweet
- Fresh
- Fruity

Highest Consumer Appreciation:
- Oriental
- Resinous
- Leathery
- Smoky
- Animal

The market appears to produce large quantities of accessible styles while highly rated perfumes tend to display greater complexity.

---

## Key Conclusion

Modern perfumery is primarily built around floral, sweet and fresh accords.

However, the perfumes receiving the strongest consumer ratings tend to rely on richer olfactory profiles including oud, leather, resins, smoke and oriental structures.

This suggests that complexity and depth may play a significant role in perceived fragrance quality.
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

# python -m src.phase_3.generate_olfactory_insights