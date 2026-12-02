from src.data_loader import load_data 
from src.country_analysis import country_distribution, top_countries, country_percentage 
 
df = load_data() 
assert not country_distribution(df).empty 
assert len(top_countries(df)) == 10 
assert abs(country_percentage(df).sum() - 100) < 0.1 
print("All country analysis tests passed!") 
