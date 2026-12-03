import pandas as pd


def analyze_employment_status(df: pd.DataFrame) -> pd.DataFrame:
    """Count developers by employment status."""
    if "Employment" not in df.columns:
        raise ValueError("Missing required column: Employment")

    counts = df["Employment"].dropna().value_counts()
    return counts.rename_axis("employment_status").reset_index(name="developer_count")
