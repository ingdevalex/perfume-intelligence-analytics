from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

TOP_N = 20

# Load dataset
df = load_dataset()

# Remove empty arrays
df = df[
    df["perfumer"].notna()
].copy()

# Explode perfumers
df = df.explode("perfumer")

# Remove empty values
df = df[
    df["perfumer"].notna()
]

df = df[
    df["perfumer"] != ""
]

# Aggregate
top_perfumers = (
    df.groupby("perfumer")
      .size()
      .reset_index(name="perfume_count")
      .sort_values(
          by="perfume_count",
          ascending=False
      )
      .head(TOP_N)
)

# Export table
export_dataframe(
    top_perfumers,
    "outputs/tables/top_perfumers.csv"
)

# Export chart
save_bar_chart(
    data=top_perfumers,
    x_column="perfume_count",
    y_column="perfumer",
    title="Top Perfumers by Number of Perfumes",
    output_path="outputs/charts/top_perfumers.png",
    figsize=(14, 10)
)

print("\n=== TOP PERFUMERS ===\n")
print(top_perfumers)
#python -m src.phase_2.top_perfumers