import pandas as pd
from src.employment_analysis import analyze_employment_status, calculate_employment_percentages


def test_analyze_employment_status():
    df = pd.DataFrame({"Employment": ["Full-time", "Part-time", "Full-time", None]})
    result = analyze_employment_status(df)
    assert result.loc[result["employment_status"] == "Full-time", "developer_count"].iloc[0] == 2
    assert result["developer_count"].sum() == 3


def test_calculate_employment_percentages():
    df = pd.DataFrame({"Employment": ["Full-time", "Part-time", "Full-time", None]})
    result = calculate_employment_percentages(df)
    assert result["percentage"].sum() == 100.0
    assert result.loc[result["employment_status"] == "Full-time", "percentage"].iloc[0] == 66.67
