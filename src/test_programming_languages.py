from src.data_loader import load_data
from src.programming_languages import analyze_programming_languages, top_programming_languages, language_popularity_percentage

def test_programming_languages():
    df = load_data()
    counts = analyze_programming_languages(df)
    assert not counts.empty
    assert counts.sum() > 0
    top = top_programming_languages(df, 10)
    assert len(top) == 10
    assert top.is_monotonic_decreasing
    percentages = language_popularity_percentage(df)
    assert abs(percentages.sum() - 100) < 0.1

if __name__ == "__main__":
    test_programming_languages()
    print("All programming languages tests passed!")
