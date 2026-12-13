from itertools import combinations

import pandas as pd

from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Configuration
TOP_N = 30
MINIMUM_OCCURRENCES = 20

# Load dataset
df = load_dataset()

# Keep only perfumes with ratings
df = df[
    df["rating"].notna()
].copy()

pair_stats = {}

for _, row in df.iterrows():

    rating = row["rating"]

    notes = []

    for column in [
        "top_notes",
        "middle_notes",
        "base_notes"
    ]:

        value = row[column]

        if value is not None:
            notes.extend(
                [
                    note
                    for note in value
                    if pd.notna(note)
                ]
            )

    notes = list(
        set(notes)
    )

    if len(notes) < 2:
        continue

    for pair in combinations(
        sorted(notes),
        2
    ):

        if pair not in pair_stats:

            pair_stats[pair] = {
                "appearance_count": 0,
                "rating_sum": 0
            }

        pair_stats[pair]["appearance_count"] += 1
        pair_stats[pair]["rating_sum"] += rating

# Build dataframe
results = []

for pair, stats in pair_stats.items():

    appearances = stats["appearance_count"]

    if appearances < MINIMUM_OCCURRENCES:
        continue

    avg_rating = (
        stats["rating_sum"]
        / appearances
    )

    results.append(
        [
            pair[0],
            pair[1],
            round(avg_rating, 2),
            appearances
        ]
    )

best_combinations = pd.DataFrame(
    results,
    columns=[
        "note_1",
        "note_2",
        "average_rating",
        "appearances"
    ]
)

best_combinations = (
    best_combinations
    .sort_values(
        by=[
            "average_rating",
            "appearances"
        ],
        ascending=False
    )
    .head(TOP_N)
)

# Export table
export_dataframe(
    best_combinations,
    "outputs/tables/best_rated_note_combinations.csv"
)

# Visualization
chart_data = best_combinations.copy()

chart_data["combination"] = (
    chart_data["note_1"]
    + " + "
    + chart_data["note_2"]
)

save_bar_chart(
    data=chart_data,
    x_column="average_rating",
    y_column="combination",
    title="Best Rated Note Combinations",
    output_path="outputs/charts/best_rated_note_combinations.png",
    figsize=(14, 12)
)

print(
    "\n=== BEST RATED NOTE COMBINATIONS ===\n"
)

print(
    best_combinations
)

print(
    "\nCSV exported: outputs/tables/best_rated_note_combinations.csv"
)

print(
    "Chart exported: outputs/charts/best_rated_note_combinations.png"
)
# python -m src.phase_3.best_rated_note_combinations