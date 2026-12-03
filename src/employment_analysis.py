import pandas as pd


def analyze_employment_status(df: pd.DataFrame) -> pd.DataFrame:
    """Count developers by employment status."""
    if "Employment" not in df.columns:
        raise ValueError("Missing required column: Employment")

    counts = df["Employment"].dropna().value_counts()
    return counts.rename_axis("employment_status").reset_index(name="developer_count")


def calculate_employment_percentages(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate the percentage of developers by employment status."""
    result = analyze_employment_status(df)
    total = result["developer_count"].sum()
    result["percentage"] = (result["developer_count"] / total * 100).round(2)
    return result


def get_top_employment_statuses(df: pd.DataFrame, top: int = 5) -> pd.DataFrame:
    """Return the most common employment statuses."""
    if top < 1:
        raise ValueError("top must be at least 1")
    return analyze_employment_status(df).head(top)
