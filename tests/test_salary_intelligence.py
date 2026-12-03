import pandas as pd
import pytest

from src.salary_intelligence import prepare_salary_data, salary_statistics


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