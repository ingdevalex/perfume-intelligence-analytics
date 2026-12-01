from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Configuration
MINIMUM_PERFUMES = 10

# Load dataset
df = load_dataset()

# Keep only valid perfumers and ratings
df = df[
    (df["rating"].notna()) &
    (df["perfumer"].notna())
].copy()

# Explode perfumer arrays
df = df.explode("perfumer")

# Clean empty values
df = df[
    df["perfumer"].notna()
]

df = df[
    df["perfumer"] != ""
]

# Aggregate
top_rated_perfumers = (
    df.groupby("perfumer")
      .agg(
          average_rating=("rating", "mean"),
          perfume_count=("perfume_name", "count")
      )
      .reset_index()
)

# Confidence filter
top_rated_perfumers = (
    top_rated_perfumers[
        top_rated_perfumers["perfume_count"]
        >= MINIMUM_PERFUMES
    ]
)

# Round ratings
top_rated_perfumers["average_rating"] = (
    top_rated_perfumers["average_rating"]
    .round(2)
)

# Ranking
top_rated_perfumers = (
    top_rated_perfumers
    .sort_values(
        by=[
            "average_rating",
            "perfume_count"
        ],
        ascending=False
    )
    .head(20)
)

# Export
export_dataframe(
    top_rated_perfumers,
    "outputs/tables/top_rated_perfumers.csv"
)

# Chart
save_bar_chart(
    data=top_rated_perfumers,
    x_column="average_rating",
    y_column="perfumer",
    title="Top Rated Perfumers",
    output_path="outputs/charts/top_rated_perfumers.png",
    figsize=(14, 10)
)

print("\n=== TOP RATED PERFUMERS ===\n")
print(top_rated_perfumers)

print(
    "\nCSV exported: outputs/tables/top_rated_perfumers.csv"
)

print(
    "Chart exported: outputs/charts/top_rated_perfumers.png"
)

# python -m src.phase_2.top_rated_perfumers