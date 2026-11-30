import pandas as pd


def top_n(
    dataframe,
    column,
    n=10
):
    """
    Return top N values for a column.
    """

    result = (
        dataframe[column]
        .value_counts()
        .head(n)
        .reset_index()
    )

    result.columns = [
        column,
        "count"
    ]

    return result