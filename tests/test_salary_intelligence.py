import pandas as pd
import pytest

from src.salary_intelligence import prepare_salary_data, salary_statistics, salary_by_country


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
