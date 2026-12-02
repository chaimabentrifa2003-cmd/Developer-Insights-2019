import pandas as pd


def analyze_undergrad_major(df: pd.DataFrame) -> pd.DataFrame:
    """Count developers by undergraduate major."""
    if "UndergradMajor" not in df.columns:
        raise ValueError("Missing required column: UndergradMajor")

    counts = df["UndergradMajor"].dropna().value_counts()
    return counts.rename_axis("undergrad_major").reset_index(name="developer_count")


def calculate_major_percentages(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate the percentage of developers for each undergraduate major."""
    result = analyze_undergrad_major(df)
    total = result["developer_count"].sum()
    result["percentage"] = (result["developer_count"] / total * 100).round(2)
    return result
