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

BEST_COMBINATIONS_FILE = Path(
    "outputs/tables/best_rated_note_combinations.csv"
)

OUTPUT_FILE = Path(
    "outputs/insights/olfactory_patterns_insights.md"
)

top_notes = pd.read_csv(TOP_NOTES_FILE)
top_accords = pd.read_csv(TOP_ACCORDS_FILE)
best_notes = pd.read_csv(BEST_NOTES_FILE)
best_accords = pd.read_csv(BEST_ACCORDS_FILE)
best_combinations = pd.read_csv(BEST_COMBINATIONS_FILE)

report = f"""
# Olfactory Patterns Intelligence Report

## Executive Summary

This report consolidates the principal olfactory patterns identified across more than 42,000 perfumes.

The analysis compares:

- Market production patterns
- Consumer appreciation patterns
- Ingredient frequency
- Olfactory family frequency
- High-performance note combinations

---

## Insight 1 - The Foundation Of Modern Perfumery

The most frequently used notes are:

- {top_notes.iloc[0]['note']}
- {top_notes.iloc[1]['note']}
- {top_notes.iloc[2]['note']}
- {top_notes.iloc[3]['note']}
- {top_notes.iloc[4]['note']}

These ingredients form the structural foundation of a large portion of the modern perfume market.

---

## Insight 2 - Dominant Market Styles

The most common accords are:

- {top_accords.iloc[0]['accord']}
- {top_accords.iloc[1]['accord']}
- {top_accords.iloc[2]['accord']}
- {top_accords.iloc[3]['accord']}
- {top_accords.iloc[4]['accord']}

This suggests that contemporary perfumery is primarily built around floral, spicy, sweet, woody and fresh structures.

---

## Insight 3 - Excellence Uses Different Ingredients

The highest-rated notes differ substantially from the most frequently used notes.

Top-rated ingredients include:

- {best_notes.iloc[0]['note']}
- {best_notes.iloc[1]['note']}
- {best_notes.iloc[2]['note']}
- {best_notes.iloc[3]['note']}
- {best_notes.iloc[4]['note']}

Many of these materials are associated with luxury perfumery and traditional high-end fragrance creation.

---

## Insight 4 - The Oud Effect

Multiple oud varieties appear among the highest-rated notes:

- Papua oud
- Chinese oud
- Assam oud
- Thai oud
- Indian oud
- Cambodian oud

This pattern strongly suggests that oud-based compositions are disproportionately represented among highly rated perfumes.

---

## Insight 5 - Best Rated Olfactory Families

The highest-rated accords are:

- {best_accords.iloc[0]['accord']}
- {best_accords.iloc[1]['accord']}
- {best_accords.iloc[2]['accord']}
- {best_accords.iloc[3]['accord']}
- {best_accords.iloc[4]['accord']}

These accords are generally associated with richer, denser and more complex fragrance structures.

---

## Insight 6 - Classical Perfumery Remains Relevant

Several highly rated materials belong to traditional perfumery:

- Civet
- Castoreum
- Oakmoss
- Frankincense
- Rose
- Jasmine

This demonstrates the continued appreciation of classical fragrance architecture.

---

## Insight 7 - Frequency Does Not Equal Excellence

Market frequency and consumer appreciation follow different patterns.

Most produced:

- Floral
- Sweet
- Fresh
- Fruity

Most appreciated:

- Chypre
- Animal
- Resinous
- Leathery
- Oriental

This indicates that the market often produces accessible olfactory profiles while consumers reward greater complexity.

---

## Insight 8 - High-Performance Note Combinations

The highest rated combinations identified include:

- {best_combinations.iloc[0]['note_1']} + {best_combinations.iloc[0]['note_2']}
- {best_combinations.iloc[1]['note_1']} + {best_combinations.iloc[1]['note_2']}
- {best_combinations.iloc[2]['note_1']} + {best_combinations.iloc[2]['note_2']}
- {best_combinations.iloc[3]['note_1']} + {best_combinations.iloc[3]['note_2']}
- {best_combinations.iloc[4]['note_1']} + {best_combinations.iloc[4]['note_2']}

These pairings appear repeatedly among perfumes with exceptional consumer ratings.

---

## Insight 9 - Grasse Jasmine As A Quality Signal

Grasse Jasmine appears repeatedly among the highest-rated note combinations.

Examples include:

- Grasse Jasmine + Patchouli
- Grasse Jasmine + Iris
- Grasse Jasmine + Oud
- Grasse Jasmine + May Rose
- Grasse Jasmine + Musk

This suggests that Grasse Jasmine may function as a recurring signature ingredient within highly appreciated perfume compositions.

---

## Key Conclusion

The perfume market is dominated by floral, sweet and fresh compositions.

However, the fragrances receiving the highest consumer appreciation tend to incorporate:

- Oud
- Animalic materials
- Resins
- Leather notes
- Luxury florals
- Classical perfumery ingredients

The findings suggest that olfactory complexity, richness and traditional craftsmanship are strongly associated with perceived fragrance quality.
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