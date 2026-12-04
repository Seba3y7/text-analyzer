import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from analyzer import analyze, summarize, tokenize, top_keywords  # noqa: E402

TEXT = "Python is great. Python is simple. Cats sleep a lot."


def test_tokenize_lowercases():
    assert tokenize("Hello World") == ["hello", "world"]


def test_top_keywords_ignores_stopwords():
    assert top_keywords(TEXT, 1) == [("python", 2)]


def test_summary_prefers_frequent_words():
    assert "Python" in summarize(TEXT, 1)


def test_analyze_counts():
    result = analyze(TEXT)
    assert result["sentences"] == 3
    assert result["words"] == 10
