from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Configuration
TOP_N = 20
MINIMUM_REVIEWS = 50

# Load dataset
df = load_dataset()

# Keep valid records
df = df[
    (df["rating"].notna()) &
    (df["review_count"].notna())
].copy()

# Global average rating
C = df["rating"].mean()

# Minimum confidence threshold
m = MINIMUM_REVIEWS

# Apply threshold
qualified = df[
    df["review_count"] >= m
].copy()

# IMDb-style weighted rating
qualified["weighted_rating"] = (
    (
        qualified["review_count"]
        / (qualified["review_count"] + m)
    ) * qualified["rating"]
) + (
    (
        m
        / (qualified["review_count"] + m)
    ) * C
)

qualified["weighted_rating"] = (
    qualified["weighted_rating"]
    .round(3)
)

# Ranking
weighted_top = (
    qualified[
        [
            "brand_name",
            "perfume_name",
            "rating",
            "review_count",
            "weighted_rating"
        ]
    ]
    .sort_values(
        by="weighted_rating",
        ascending=False
    )
    .head(TOP_N)
)

# Export table
export_dataframe(
    weighted_top,
    "outputs/tables/weighted_ratings.csv"
)

# Visualization
chart_data = weighted_top.copy()

chart_data["display_name"] = (
    chart_data["perfume_name"]
)

save_bar_chart(
    data=chart_data,
    x_column="weighted_rating",
    y_column="display_name",
    title="Top Weighted Perfume Ratings",
    output_path="outputs/charts/weighted_ratings.png",
    figsize=(14, 10)
)

print("\n=== WEIGHTED PERFUME RATINGS ===\n")
print(weighted_top)

print(
    "\nGlobal Average Rating:",
    round(C, 3)
)

print(
    "\nCSV exported: outputs/tables/weighted_ratings.csv"
)

print(
    "Chart exported: outputs/charts/weighted_ratings.png"
)

# python -m src.phase_2.weighted_ratings