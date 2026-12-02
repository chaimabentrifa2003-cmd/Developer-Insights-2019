
import pandas as pd


def age_analysis(df: pd.DataFrame) -> pd.Series:
    """Analyze developers by age."""
    ages = pd.to_numeric(df["Age"], errors="coerce").dropna()
    return ages.value_counts().sort_index()


def gender_analysis(df: pd.DataFrame) -> pd.Series:
    """Analyze developers by gender."""
    return df["Gender"].dropna().value_counts()


def demographics_summary(df: pd.DataFrame) -> dict:
    """Generate basic demographic statistics."""
    ages = pd.to_numeric(df["Age"], errors="coerce").dropna()

    return {
        "total_developers": len(df),
        "average_age": round(ages.mean(), 2),
        "median_age": round(ages.median(), 2),
        "gender_categories": df["Gender"].nunique()
    }

def age_statistics(df: pd.DataFrame) -> dict:
    """Calculate statistical indicators about developers' age."""
    ages = pd.to_numeric(df["Age"], errors="coerce").dropna()

    return {
        "minimum_age": ages.min(),
        "maximum_age": ages.max(),
        "average_age": round(ages.mean(), 2),
        "median_age": round(ages.median(), 2)
    }

def gender_percentage(df: pd.DataFrame) -> pd.Series:
    """Calculate the percentage of developers by gender."""
    return df["Gender"].dropna().value_counts(normalize=True).mul(100).round(2)
