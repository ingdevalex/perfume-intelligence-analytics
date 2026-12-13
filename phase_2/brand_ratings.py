from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Configuration
MINIMUM_PERFUMES = 20

# Load dataset
df = load_dataset()

# Keep only valid ratings
df = df[
    df["rating"].notna()
].copy()

# Aggregate by brand
brand_ratings = (
    df.groupby("brand_name")
      .agg(
          average_rating=("rating", "mean"),
          perfume_count=("perfume_name", "count")
      )
      .reset_index()
)

# Confidence filter
brand_ratings = (
    brand_ratings[
        brand_ratings["perfume_count"] >= MINIMUM_PERFUMES
    ]
)

# Round
brand_ratings["average_rating"] = (
    brand_ratings["average_rating"]
    .round(2)
)

# Ranking
brand_ratings = (
    brand_ratings
    .sort_values(
        by=[
            "average_rating",
            "perfume_count"
        ],
        ascending=False
    )
    .head(20)
)

# Export table
export_dataframe(
    brand_ratings,
    "outputs/tables/brand_ratings.csv"
)

# Chart
save_bar_chart(
    data=brand_ratings,
    x_column="average_rating",
    y_column="brand_name",
    title="Top Rated Brands",
    output_path="outputs/charts/brand_ratings.png",
    figsize=(14, 10)
)

print("\n=== TOP RATED BRANDS ===\n")
print(brand_ratings)

print(
    "\nCSV exported: outputs/tables/brand_ratings.csv"
)

print(
    "Chart exported: outputs/charts/brand_ratings.png"
)

## python -m src.phase_2.brand_ratings