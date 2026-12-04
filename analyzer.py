"""Text Analyzer: count words, find top keywords, and build a short summary.

No external libraries needed. Run: python analyzer.py sample.txt
"""
import argparse
import re
from collections import Counter

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "is", "are", "was", "were", "to", "of",
    "in", "on", "for", "with", "as", "at", "by", "it", "this", "that", "from",
    "be", "has", "have", "had", "not", "we", "you", "they", "i", "he", "she",
}


def tokenize(text):
    """Lowercase the text and return a list of words."""
    return re.findall(r"[a-z']+", text.lower())


def top_keywords(text, n=5):
    """Return the n most common words (ignoring stopwords) as (word, count)."""
    words = [w for w in tokenize(text) if w not in STOPWORDS and len(w) > 2]
    return Counter(words).most_common(n)


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]


def summarize(text, max_sentences=2):
    """Pick the sentences whose words are the most frequent in the whole text."""
    sentences = split_sentences(text)
    freq = Counter(w for w in tokenize(text) if w not in STOPWORDS)
    scored = []
    for index, sentence in enumerate(sentences):
        words = tokenize(sentence)
        score = sum(freq[w] for w in words) / (len(words) or 1)
        scored.append((score, index, sentence))
    best = sorted(scored, reverse=True)[:max_sentences]
    best.sort(key=lambda item: item[1])  # keep original order
    return " ".join(s for _, _, s in best)


def analyze(text):
    words = tokenize(text)
    return {
        "words": len(words),
        "sentences": len(split_sentences(text)),
        "unique_words": len(set(words)),
        "keywords": top_keywords(text),
        "summary": summarize(text),
    }


def main():
    parser = argparse.ArgumentParser(description="Analyze a text file")
    parser.add_argument("file", help="path to a .txt file")
    args = parser.parse_args()
    with open(args.file, encoding="utf-8") as f:
        result = analyze(f.read())
    print(f"Words: {result['words']}")
    print(f"Sentences: {result['sentences']}")
    print(f"Unique words: {result['unique_words']}")
    print("Top keywords:")
    for word, count in result["keywords"]:
        print(f"  {word}: {count}")
    print("Summary:", result["summary"])


if __name__ == "__main__":
    main()
