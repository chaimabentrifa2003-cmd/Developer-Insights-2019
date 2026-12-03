import pandas as pd
from src.education_analysis import analyze_undergrad_major, calculate_major_percentages


def test_analyze_undergrad_major():
    df = pd.DataFrame({"UndergradMajor": ["Computer science", "Mathematics", "Computer science", None]})
    result = analyze_undergrad_major(df)
    assert result.loc[result["undergrad_major"] == "Computer science", "developer_count"].iloc[0] == 2
    assert result["developer_count"].sum() == 3


def test_calculate_major_percentages():
    df = pd.DataFrame({"UndergradMajor": ["Computer science", "Mathematics", "Computer science", None]})
    result = calculate_major_percentages(df)
    assert result["percentage"].sum() == 100.0
    assert result.loc[result["undergrad_major"] == "Computer science", "percentage"].iloc[0] == 66.67


def test_get_top_undergrad_majors():
    from src.education_analysis import get_top_undergrad_majors
    df = pd.DataFrame({"UndergradMajor": ["Computer science", "Mathematics", "Computer science", "Web development"]})
    result = get_top_undergrad_majors(df, top=2)
    assert len(result) == 2
    assert result.iloc[0]["undergrad_major"] == "Computer science"
