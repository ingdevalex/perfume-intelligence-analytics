from collections import Counter

import pandas as pd

from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

TOP_N = 30
SUCCESS_THRESHOLD = 8.0

df = load_dataset()

df = df[
    df["rating"].notna()
].copy()

all_notes = []
successful_notes = []

for _, row in df.iterrows():

    notes = []

    for column in [
        "top_notes",
        "middle_notes",
        "base_notes"
    ]:

        value = row[column]

        if value is not None:

            notes.extend(
                [
                    note
                    for note in value
                    if pd.notna(note)
                ]
            )

    notes = list(set(notes))

    all_notes.extend(notes)

    if row["rating"] >= SUCCESS_THRESHOLD:
        successful_notes.extend(notes)

market_counter = Counter(all_notes)
success_counter = Counter(successful_notes)

market_total = sum(
    market_counter.values()
)

success_total = sum(
    success_counter.values()
)

results = []

for note in success_counter:

    market_freq = (
        market_counter[note]
        / market_total
    )

    success_freq = (
        success_counter[note]
        / success_total
    )

    lift = (
        success_freq
        / market_freq
    )

    results.append(
        [
            note,
            round(lift, 2),
            success_counter[note],
            market_counter[note]
        ]
    )

signature = pd.DataFrame(
    results,
    columns=[
        "note",
        "lift",
        "success_count",
        "market_count"
    ]
)

signature = (
    signature[
        signature["success_count"] >= 20
    ]
    .sort_values(
        "lift",
        ascending=False
    )
    .head(TOP_N)
)

export_dataframe(
    signature,
    "outputs/tables/successful_olfactory_signature.csv"
)

save_bar_chart(
    data=signature,
    x_column="lift",
    y_column="note",
    title="Successful Olfactory Signature",
    output_path="outputs/charts/successful_olfactory_signature.png",
    figsize=(14, 12)
)

print(
    "\n=== SUCCESSFUL OLFACTORY SIGNATURE ===\n"
)

print(signature)

# python -m src.phase_3.successful_olfactory_signature