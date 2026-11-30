from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns


def save_bar_chart(
    data,
    x_column,
    y_column,
    title,
    output_path,
    figsize=(12, 6)
):
    """
    Save bar chart to PNG.
    """

    output_file = Path(output_path)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    plt.figure(figsize=figsize)

    sns.barplot(
        data=data,
        x=x_column,
        y=y_column
    )

    plt.title(title)

    plt.tight_layout()

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(
        f"Chart exported: {output_file}"
    )