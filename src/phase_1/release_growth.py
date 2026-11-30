from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Load dataset
df = load_dataset()

# Keep only valid years
df = df[
    df["release_year"].notna()
].copy()

# Convert to integer
df["release_year"] = (
    df["release_year"]
    .astype(int)
)

# Build decade
df["decade"] = (
    df["release_year"] // 10
) * 10

# Aggregate
release_growth = (
    df.groupby("decade")
      .size()
      .reset_index(name="perfume_count")
      .sort_values("decade")
)

# Growth rate
release_growth["growth_pct"] = (
    release_growth["perfume_count"]
    .pct_change()
    * 100
)

release_growth["growth_pct"] = (
    release_growth["growth_pct"]
    .round(2)
)

# Export table
export_dataframe(
    release_growth,
    "outputs/tables/release_growth.csv"
)

# Remove first row (NaN growth)
growth_chart = (
    release_growth
    .dropna(subset=["growth_pct"])
)

# Export chart
save_bar_chart(
    data=growth_chart,
    x_column="growth_pct",
    y_column="decade",
    title="Perfume Release Growth by Decade (%)",
    output_path="outputs/charts/release_growth.png",
    figsize=(14, 10)
)

print("\n=== RELEASE GROWTH BY DECADE ===\n")
print(release_growth)

print(
    "\nCSV exported: outputs/tables/release_growth.csv"
)

print(
    "Chart exported: outputs/charts/release_growth.png"
)
##python -m src.phase_1.release_growth