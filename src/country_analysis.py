import pandas as pd 
def country_distribution(df): 
    """Count developers by country.""" 
    return df["Country"].dropna().value_counts() 
 
def top_countries(df, top=10): 
    """Return the top countries by number of developers.""" 
    return country_distribution(df).head(top) 
