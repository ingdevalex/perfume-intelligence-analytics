from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Load dataset
df = load_dataset()

# Remove missing years
df = df[
    df["release_year"].notna()
].copy()

# Convert year to integer
df["release_year"] = (
    df["release_year"]
    .astype(int)
)

# Build decade column
df["decade"] = (
    df["release_year"] // 10
) * 10

# Aggregate by decade
perfumes_by_decade = (
    df.groupby("decade")
      .size()
      .reset_index(name="perfume_count")
      .sort_values("decade")
)

# Export CSV
export_dataframe(
    perfumes_by_decade,
    "outputs/tables/perfumes_by_decade.csv"
)

# Generate chart
save_bar_chart(
    data=perfumes_by_decade,
    x_column="perfume_count",
    y_column="decade",
    title="Perfumes Released by Decade",
    output_path="outputs/charts/perfumes_by_decade.png",
    figsize=(14, 10)
)

print("\n=== PERFUMES BY DECADE ===\n")
print(perfumes_by_decade)

print(
    "\nCSV exported: outputs/tables/perfumes_by_decade.csv"
)

print(
    "Chart exported: outputs/charts/perfumes_by_decade.png"
)

##python -m src.phase_1.perfumes_by_decade