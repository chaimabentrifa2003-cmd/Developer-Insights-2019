import pandas as pd 
def country_distribution(df): 
    """Count developers by country.""" 
    return df["Country"].dropna().value_counts() 
