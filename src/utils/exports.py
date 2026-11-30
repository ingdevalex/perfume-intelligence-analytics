from pathlib import Path


def ensure_directory(path: str):
    """
    Creates a directory if it does not exist.
    """
    Path(path).mkdir(
        parents=True,
        exist_ok=True
    )


def export_dataframe(df, output_path):
    """
    Export dataframe to CSV.
    """

    output_file = Path(output_path)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        output_file,
        index=False
    )

    print(
        f"CSV exported: {output_file}"
    )


def export_text(text, output_path):
    """
    Export text report.
    """

    output_file = Path(output_path)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:
        file.write(text)

    print(
        f"Report exported: {output_file}"
    )