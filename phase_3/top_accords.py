from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

import pandas as pd

# Configuration
TOP_N = 30

# Load dataset
df = load_dataset()

# Extract accords
all_accords = (
    df["main_accords"]
    .explode()
    .dropna()
)

# Frequency table
top_accords = (
    pd.Series(all_accords)
      .value_counts()
      .head(TOP_N)
      .reset_index()
)

top_accords.columns = [
    "accord",
    "frequency"
]

# Export table
export_dataframe(
    top_accords,
    "outputs/tables/top_accords.csv"
)

# Export chart
save_bar_chart(
    data=top_accords,
    x_column="frequency",
    y_column="accord",
    title="Top Accords in Perfume Dataset",
    output_path="outputs/charts/top_accords.png",
    figsize=(14, 12)
)

print("\n=== TOP ACCORDS ===\n")
print(top_accords)

print(
    "\nCSV exported: outputs/tables/top_accords.csv"
)

print(
    "Chart exported: outputs/charts/top_accords.png"
)

#python -m src.phase_3.top_accords