import pandas as pd

def analyze_programming_languages(df):
    """Analyze programming languages used by developers."""
    languages = df["LanguageWorkedWith"].dropna()
    all_languages = languages.str.split(";").explode()
    return all_languages.value_counts()


def top_programming_languages(df, n=10):
    """Return the most popular programming languages."""
    return analyze_programming_languages(df).head(n)
