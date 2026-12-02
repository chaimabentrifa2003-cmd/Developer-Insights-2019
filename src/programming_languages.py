import pandas as pd

def analyze_programming_languages(df):
    """Analyze programming languages used by developers."""
    languages = df["LanguageWorkedWith"].dropna()
    all_languages = languages.str.split(";").explode()
    return all_languages.value_counts()
