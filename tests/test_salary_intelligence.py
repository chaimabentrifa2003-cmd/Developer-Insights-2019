import pandas as pd
import pytest

from src.salary_intelligence import prepare_salary_data, salary_statistics, salary_by_country, salary_by_developer_type, salary_by_experience


def test_prepare_salary_data_removes_invalid_salaries():
    df = pd.DataFrame({
        "ConvertedComp": [50000, None, 0, -100, 75000]
    })

    result = prepare_salary_data(df)

    assert len(result) == 2
    assert result["ConvertedComp"].tolist() == [50000, 75000]


def test_salary_statistics_returns_correct_values():
    df = pd.DataFrame({
        "ConvertedComp": [10000, 20000, 30000, 40000, 50000]
    })

    result = salary_statistics(df)

    assert result["count"] == 5
    assert result["median"] == 30000
    assert result["mean"] == 30000
    assert result["min"] == 10000
    assert result["max"] == 50000


def test_prepare_salary_data_requires_salary_column():
    df = pd.DataFrame({"Country": ["Tunisia", "France"]})

    with pytest.raises(ValueError):
        prepare_salary_data(df)

def test_salary_by_country_filters_small_samples_and_sorts():
    df = pd.DataFrame({"Country": ["A", "A", "A", "B", "B", "C", "C", "C"], "ConvertedComp": [10, 20, 30, 1000, 2000, 40, 50, 60]})
    result = salary_by_country(df, top=10, min_responses=3)
    assert result["Country"].tolist() == ["C", "A"]
    assert result["count"].tolist() == [3, 3]


def test_salary_by_country_requires_country_column():
    df = pd.DataFrame({"ConvertedComp": [100, 200]})
    with pytest.raises(ValueError):
        salary_by_country(df)


def test_salary_by_developer_type_splits_roles_and_sorts():
    df = pd.DataFrame({"DevType": ["Developer, back-end;Developer, front-end", "Developer, back-end", "Developer, front-end", "Designer"], "ConvertedComp": [100, 200, 300, 1000]})
    result = salary_by_developer_type(df, top=10, min_responses=2)
    assert result["DevType"].tolist() == ["Developer, front-end", "Developer, back-end"]
    assert result["count"].tolist() == [2, 2]


def test_salary_by_developer_type_requires_devtype_column():
    df = pd.DataFrame({"ConvertedComp": [100, 200]})
    with pytest.raises(ValueError):
        salary_by_developer_type(df)


def test_salary_by_experience_converts_special_values_and_sorts():
    df = pd.DataFrame({"YearsCode": ["Less than 1 year", "1", "2", "More than 50 years", "2"], "ConvertedComp": [100, 200, 300, 500, 400]})
    result = salary_by_experience(df, min_responses=1)
    assert result["YearsCode"].tolist() == [0.5, 1.0, 2.0, 51.0]
    assert result["count"].tolist() == [1, 1, 2, 1]
    assert result.loc[result["YearsCode"] == 2.0, "median"].iloc[0] == 350


def test_salary_by_experience_requires_yearscode_column():
    df = pd.DataFrame({"ConvertedComp": [100, 200]})
    with pytest.raises(ValueError):
        salary_by_experience(df)
