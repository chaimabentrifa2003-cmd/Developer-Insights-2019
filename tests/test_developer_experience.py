import pandas as pd
import pytest
from src.developer_experience import satisfaction_analysis, work_hours_analysis, remote_work_analysis, work_challenges_analysis


def test_satisfaction_analysis():
    df = pd.DataFrame({"JobSat": ["Satisfied", "Satisfied", "Dissatisfied", None]})
    result = satisfaction_analysis(df, "JobSat")
    assert result.loc["Satisfied", "count"] == 2


def test_satisfaction_invalid_column():
    with pytest.raises(ValueError):
        satisfaction_analysis(pd.DataFrame(), "Unknown")


def test_work_hours_analysis():
    df = pd.DataFrame({"WorkWeekHrs": [40, 50, 4850, 35]})
    result = work_hours_analysis(df)
    assert result["max"] <= 168


def test_remote_work_analysis():
    df = pd.DataFrame({"WorkRemote": ["Remote", "Office", "Remote"]})
    result = remote_work_analysis(df)
    assert result.loc["Remote", "count"] == 2


def test_work_challenges_analysis():
    df = pd.DataFrame({"WorkChallenge": ["Meetings;Distractions", "Meetings"]})
    result = work_challenges_analysis(df)
    assert result.loc["Meetings"] == 2


def test_satisfaction_percentages_exclude_missing():
    df = pd.DataFrame({"JobSat": ["Satisfied", "Dissatisfied", None]})
    result = satisfaction_analysis(df, "JobSat")
    assert round(result["percentage"].sum(), 2) == 100.00


def test_work_hours_excludes_outliers():
    df = pd.DataFrame({"WorkWeekHrs": [40, 50, 4850, 35]})
    result = work_hours_analysis(df)
    assert result["count"] == 3
