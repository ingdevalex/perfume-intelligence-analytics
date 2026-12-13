from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

import pandas as pd

# Configuration
TOP_N = 30
MINIMUM_APPEARANCES = 20

# Load dataset
df = load_dataset()

# Keep perfumes with ratings
df = df[
    df["rating"].notna()
].copy()

# Combine all notes
notes_frames = []

for column in [
    "top_notes",
    "middle_notes",
    "base_notes"
]:
    temp = df[
        [column, "rating"]
    ].copy()

    temp = temp.explode(column)

    temp = temp.dropna()

    temp = temp.rename(
        columns={
            column: "note"
        }
    )

    notes_frames.append(temp)

notes_df = pd.concat(
    notes_frames,
    ignore_index=True
)

# Aggregate
best_rated_notes = (
    notes_df
    .groupby("note")
    .agg(
        average_rating=("rating", "mean"),
        appearances=("rating", "count")
    )
    .reset_index()
)

# Filter low-frequency notes
best_rated_notes = (
    best_rated_notes[
        best_rated_notes["appearances"]
        >= MINIMUM_APPEARANCES
    ]
)

# Round values
best_rated_notes["average_rating"] = (
    best_rated_notes["average_rating"]
    .round(2)
)

# Ranking
best_rated_notes = (
    best_rated_notes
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
    best_rated_notes,
    "outputs/tables/best_rated_notes.csv"
)

# Export chart
save_bar_chart(
    data=best_rated_notes,
    x_column="average_rating",
    y_column="note",
    title="Best Rated Notes",
    output_path="outputs/charts/best_rated_notes.png",
    figsize=(14, 12)
)

print("\n=== BEST RATED NOTES ===\n")
print(best_rated_notes)

print(
    "\nCSV exported: outputs/tables/best_rated_notes.csv"
)

print(
    "Chart exported: outputs/charts/best_rated_notes.png"
)

##python -m src.phase_3.best_rated_notes