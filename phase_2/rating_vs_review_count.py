from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe

import pandas as pd
import matplotlib.pyplot as plt


# Load dataset
df = load_dataset()

# Keep only valid values
df = df[
    (df["rating"].notna()) &
    (df["review_count"].notna())
].copy()

# Export analysis dataset
analysis_df = df[
    [
        "brand_name",
        "perfume_name",
        "rating",
        "review_count"
    ]
]

export_dataframe(
    analysis_df,
    "outputs/tables/rating_vs_review_count.csv"
)

# Correlation
correlation = (
    analysis_df["rating"]
    .corr(
        analysis_df["review_count"]
    )
)

# Scatter plot
plt.figure(figsize=(12, 8))

plt.scatter(
    analysis_df["review_count"],
    analysis_df["rating"],
    alpha=0.4
)

plt.xlabel("Review Count")
plt.ylabel("Rating")
plt.title("Rating vs Review Count")

plt.tight_layout()

plt.savefig(
    "outputs/charts/rating_vs_review_count.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\n=== RATING VS REVIEW COUNT ===\n")

print(
    f"Correlation: {correlation:.4f}"
)

print(
    "\nCSV exported: outputs/tables/rating_vs_review_count.csv"
)

print(
    "Chart exported: outputs/charts/rating_vs_review_count.png"
)

"""
0.70 a 1.00
→ fuerte relación positiva

0.30 a 0.69
→ relación moderada

0.00 a 0.29
→ relación débil

0.00
→ prácticamente ninguna relación

negativa
→ los más populares reciben peores valoraciones
"""

# python -m src.phase_2.rating_vs_review_count