import pytest
from src.data_loader import load_data
from src.country_analysis import country_distribution, top_countries, country_percentage

@pytest.fixture(scope="module")
def df():
    return load_data()

def test_country_distribution(df):
    assert not country_distribution(df).empty

def test_top_countries(df):
    assert len(top_countries(df)) == 10

def test_country_percentage(df):
    assert abs(country_percentage(df).sum() - 100) < 0.1
