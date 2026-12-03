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


def salary_by_country(df: pd.DataFrame, top: int = 10, min_responses: int = 50) -> pd.DataFrame:
    data = prepare_salary_data(df)
    if "Country" not in data.columns:
        raise ValueError("The dataset must contain a Country column.")
    result = data.dropna(subset=["Country"]).groupby("Country")["ConvertedComp"].agg(["count", "median", "mean"])
    result = result[result["count"] >= min_responses].sort_values("median", ascending=False).head(top).reset_index()
    return result


def salary_by_developer_type(df: pd.DataFrame, top: int = 10, min_responses: int = 50) -> pd.DataFrame:
    data = prepare_salary_data(df)
    if "DevType" not in data.columns:
        raise ValueError("The dataset must contain a DevType column.")
    roles = data.dropna(subset=["DevType"])[["DevType", "ConvertedComp"]].copy()
    roles["DevType"] = roles["DevType"].astype(str).str.split(";")
    roles = roles.explode("DevType")
    roles["DevType"] = roles["DevType"].str.strip()
    roles = roles[roles["DevType"] != ""]
    result = roles.groupby("DevType")["ConvertedComp"].agg(["count", "median", "mean"])
    result = result[result["count"] >= min_responses].sort_values("median", ascending=False).head(top).reset_index()
    return result


def salary_by_experience(df: pd.DataFrame, min_responses: int = 50) -> pd.DataFrame:
    data = prepare_salary_data(df)
    if "YearsCode" not in data.columns:
        raise ValueError("The dataset must contain a YearsCode column.")
    data["YearsCode"] = data["YearsCode"].replace({"Less than 1 year": 0.5, "More than 50 years": 51})
    data["YearsCode"] = pd.to_numeric(data["YearsCode"], errors="coerce")
    data = data.dropna(subset=["YearsCode"])
    result = data.groupby("YearsCode")["ConvertedComp"].agg(["count", "median", "mean"])
    result = result[result["count"] >= min_responses].sort_index().reset_index()
    return result
