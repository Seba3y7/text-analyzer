# Text Analyzer

A small Python command-line tool. It reads a text file and prints the word count, sentence count, top keywords, and a short extractive summary.

## Why I built it
To practice Python basics used in AI/NLP work: tokenizing text, counting with `collections.Counter`, and a simple scoring idea for summaries.

## How it works
1. `tokenize` splits text into lowercase words.
2. `top_keywords` counts words, skipping common ones like "the" and "and".
3. `summarize` scores each sentence by how frequent its words are in the whole text and keeps the best sentences in their original order.

## Run
```bash
python analyzer.py sample.txt
```

## Test
```bash
pip install pytest
pytest
```

## Ideas to extend
- Add Arabic stopwords
- Export the result as JSON
- Read from a URL
