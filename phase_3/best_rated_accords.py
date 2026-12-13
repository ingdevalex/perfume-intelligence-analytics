from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

import pandas as pd

# Configuration
TOP_N = 20
MINIMUM_APPEARANCES = 50

# Load dataset
df = load_dataset()

# Keep perfumes with ratings
df = df[
    df["rating"].notna()
].copy()

# Explode accords
accords_df = (
    df[
        ["main_accords", "rating"]
    ]
    .explode("main_accords")
    .dropna()
)

accords_df = accords_df.rename(
    columns={
        "main_accords": "accord"
    }
)

# Aggregate
best_rated_accords = (
    accords_df
    .groupby("accord")
    .agg(
        average_rating=("rating", "mean"),
        appearances=("rating", "count")
    )
    .reset_index()
)

# Confidence filter
best_rated_accords = (
    best_rated_accords[
        best_rated_accords["appearances"]
        >= MINIMUM_APPEARANCES
    ]
)

# Round
best_rated_accords["average_rating"] = (
    best_rated_accords["average_rating"]
    .round(2)
)

# Ranking
best_rated_accords = (
    best_rated_accords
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
    best_rated_accords,
    "outputs/tables/best_rated_accords.csv"
)

# Export chart
save_bar_chart(
    data=best_rated_accords,
    x_column="average_rating",
    y_column="accord",
    title="Best Rated Accords",
    output_path="outputs/charts/best_rated_accords.png",
    figsize=(14, 10)
)

print("\n=== BEST RATED ACCORDS ===\n")
print(best_rated_accords)

print(
    "\nCSV exported: outputs/tables/best_rated_accords.csv"
)

print(
    "Chart exported: outputs/charts/best_rated_accords.png"
)

# python -m src.phase_3.best_rated_accords