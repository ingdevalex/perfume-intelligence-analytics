from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Load dataset
df = load_dataset()

# Keep only perfumes with rating and reviews
df = df[
    (df["rating"].notna()) &
    (df["review_count"].notna())
].copy()

# Minimum confidence filter
df = df[
    df["review_count"] >= 50
]

# Ranking
top_rated = (
    df[
        [
            "brand_name",
            "perfume_name",
            "rating",
            "review_count"
        ]
    ]
    .sort_values(
        by=["rating", "review_count"],
        ascending=False
    )
    .head(20)
)

# Export CSV
export_dataframe(
    top_rated,
    "outputs/tables/top_rated_perfumes.csv"
)

# Visualization
chart_data = (
    top_rated
    .copy()
)

chart_data["display_name"] = (
    chart_data["perfume_name"]
)

save_bar_chart(
    data=chart_data,
    x_column="rating",
    y_column="display_name",
    title="Top Rated Perfumes",
    output_path="outputs/charts/top_rated_perfumes.png",
    figsize=(14, 10)
)

print("\n=== TOP RATED PERFUMES ===\n")
print(top_rated)


## python -m src.phase_2.top_rated_perfumes