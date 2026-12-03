import pandas as pd


def prepare_salary_data(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only rows with valid, positive converted salaries."""
    if "ConvertedComp" not in df.columns:
        raise ValueError("The dataset must contain a ConvertedComp column.")

    result = df.copy()
    result["ConvertedComp"] = pd.to_numeric(
        result["ConvertedComp"], errors="coerce"
    )

    return result[result["ConvertedComp"] > 0].copy()


def salary_statistics(df: pd.DataFrame) -> dict:
    """Calculate robust descriptive statistics for developer salaries."""
    data = prepare_salary_data(df)
    salaries = data["ConvertedComp"]

    return {
        "count": int(salaries.count()),
        "median": float(salaries.median()),
        "mean": float(salaries.mean()),
        "q1": float(salaries.quantile(0.25)),
        "q3": float(salaries.quantile(0.75)),
        "p90": float(salaries.quantile(0.90)),
        "min": float(salaries.min()),
        "max": float(salaries.max()),
    }