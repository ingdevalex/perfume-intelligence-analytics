from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Load dataset
df = load_dataset()

# Remove records without release year
df = df[
    df["release_year"].notna()
].copy()

# Convert year to integer
df["release_year"] = (
    df["release_year"]
    .astype(int)
)

# Aggregate
perfumes_by_year = (
    df.groupby("release_year")
      .size()
      .reset_index(name="perfume_count")
      .sort_values("release_year")
)

# Export table
export_dataframe(
    perfumes_by_year,
    "outputs/tables/perfumes_by_year.csv"
)

# Generate chart
save_bar_chart(
    data=perfumes_by_year,
    x_column="perfume_count",
    y_column="release_year",
    title="Perfumes Released by Year",
    output_path="outputs/charts/perfumes_by_year.png",
    figsize=(14, 18)
)

print(perfumes_by_year.tail(20))

##python -m src.phase_1.perfumes_by_year