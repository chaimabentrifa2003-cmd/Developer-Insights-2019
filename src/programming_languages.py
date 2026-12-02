import pandas as pd

def analyze_programming_languages(df):
    """Analyze programming languages used by developers."""
    languages = df["LanguageWorkedWith"].dropna()
    all_languages = languages.str.split(";").explode()
    return all_languages.value_counts()


def top_programming_languages(df, n=10):
    """Return the most popular programming languages."""
    return analyze_programming_languages(df).head(n)


def language_popularity_percentage(df):
    """Calculate the popularity percentage of each language."""
    counts = analyze_programming_languages(df)
    return (counts / counts.sum() * 100).round(2)
