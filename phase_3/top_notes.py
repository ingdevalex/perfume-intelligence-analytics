from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

# Configuration
TOP_N = 30

# Load dataset
df = load_dataset()

# Combine note pyramids
all_notes = []

for column in [
    "top_notes",
    "middle_notes",
    "base_notes"
]:
    notes = (
        df[column]
        .explode()
        .dropna()
        .tolist()
    )

    all_notes.extend(notes)

# Build frequency table
import pandas as pd

top_notes = (
    pd.Series(all_notes)
      .value_counts()
      .head(TOP_N)
      .reset_index()
)

top_notes.columns = [
    "note",
    "frequency"
]

# Export table
export_dataframe(
    top_notes,
    "outputs/tables/top_notes.csv"
)

# Export chart
save_bar_chart(
    data=top_notes,
    x_column="frequency",
    y_column="note",
    title="Top Notes in Perfume Dataset",
    output_path="outputs/charts/top_notes.png",
    figsize=(14, 12)
)

print("\n=== TOP NOTES ===\n")
print(top_notes)

#python -m src.phase_3.top_notes