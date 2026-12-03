import pandas as pd

from src.eda import (
    dataset_shape,
    missing_summary,
    column_types,
    numeric_summary,
    categorical_counts,
)


def sample_df():
    return pd.DataFrame({"a": [1, None, 3], "b": ["x", "y", None]})


def test_dataset_shape():
    assert dataset_shape(sample_df()) == (3, 2)


def test_missing_summary_counts():
    summary = missing_summary(sample_df())
    assert summary.loc["a", "missing"] == 1
    assert summary.loc["b", "missing"] == 1


def test_column_types():
    result = column_types(sample_df())
    assert result.loc["a", "dtype"] == "float64"
    assert result.loc["b", "dtype"] == "object"


def test_numeric_summary():
    result = numeric_summary(sample_df())
    assert "mean" in result.columns
    assert result.loc["a", "mean"] == 2.0


def test_categorical_counts():
    result = categorical_counts(sample_df(), columns=["b"])
    assert result["b"].loc["x"] == 1
    assert result["b"].loc["y"] == 1


def test_categorical_counts_top_limit():
    df = pd.DataFrame({"b": ["Python", "Python", "Java", "C++"]})
    result = categorical_counts(df, columns=["b"], top=2)
    assert len(result["b"]) == 2
    assert result["b"].iloc[0] == 2


def test_missing_summary_percentage():
    df = pd.DataFrame({"a": [1, None, 3, None], "b": ["x", "y", "z", "w"]})
    result = missing_summary(df)
    assert result.loc["a", "missing_pct"] == 50.0
    assert result.loc["b", "missing_pct"] == 0.0


def test_missing_summary_top_limit():
    df = pd.DataFrame({"a": [None, 1], "b": [None, None], "c": [1, 2]})
    result = missing_summary(df, top=2)
    assert len(result) == 2
    assert result.iloc[0]["missing"] == 2


def test_categorical_counts_handles_missing_and_unknown_columns():
    df = pd.DataFrame({"b": ["Python", None, "Python"]})
    result = categorical_counts(df, columns=["b", "unknown"])
    assert list(result.keys()) == ["b"]
    assert result["b"].loc["Python"] == 2
    assert result["b"].loc[pd.isna(result["b"].index)].iloc[0] == 1
