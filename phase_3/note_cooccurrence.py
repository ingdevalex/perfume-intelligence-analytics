from itertools import combinations
from collections import Counter

import pandas as pd

from src.utils.loader import load_dataset
from src.utils.exports import export_dataframe

TOP_N = 30

df = load_dataset()

pair_counter = Counter()

for _, row in df.iterrows():

    notes = []

    for column in [
        "top_notes",
        "middle_notes",
        "base_notes"
    ]:

        value = row[column]

        if value is not None:
            notes.extend(list(value))

    notes = sorted(
        set(
            note for note in notes
            if pd.notna(note)
        )
    )

    for pair in combinations(
        notes,
        2
    ):
        pair_counter[pair] += 1

cooccurrence = (
    pd.DataFrame(
        pair_counter.items(),
        columns=[
            "pair",
            "frequency"
        ]
    )
)

cooccurrence["note_1"] = (
    cooccurrence["pair"]
    .apply(lambda x: x[0])
)

cooccurrence["note_2"] = (
    cooccurrence["pair"]
    .apply(lambda x: x[1])
)

cooccurrence = (
    cooccurrence[
        [
            "note_1",
            "note_2",
            "frequency"
        ]
    ]
    .sort_values(
        "frequency",
        ascending=False
    )
    .head(TOP_N)
)

export_dataframe(
    cooccurrence,
    "outputs/tables/note_cooccurrence.csv"
)

print(
    "\n=== TOP NOTE COMBINATIONS ===\n"
)

print(
    cooccurrence
)

# python -m src.phase_3.note_cooccurrence