# text-analyzer

A small command line tool in Python. It reads a text file and prints the word and sentence counts, the words that repeat most, and a two sentence summary.

## The problem

I read long text files (lecture notes, articles) and I wanted a quick answer to "how long is this and what is it about" without opening a word processor or a website. It is also the first thing I built to understand how a summarizer works, because counting and ranking words is the base of a lot of text work.

It is for anyone who wants a one line read on a text file, and for me as practice with the Python standard library.

## How it works

The text is lowercased and split into words with a regular expression, then counted with `collections.Counter`. The summary scores each sentence by how frequent its words are in the whole text, keeps the two best, and prints them in their original order.

## Features

- Word count, sentence count and number of unique words.
- Top 5 keywords, skipping common words like "the", "and" and "is".
- A two sentence summary that keeps the sentences in the order they appear.
- `sample.txt` is included, so it runs with no setup.
- No dependencies: standard library only.

## Run it

```bash
python3 analyzer.py sample.txt
```

```
Words: 41
Sentences: 5
Unique words: 32
Top keywords:
  machine: 3
  learning: 3
  models: 3
  data: 2
  part: 1
Summary: Machine learning models learn patterns from data. Good data matters more than complex models.
```

## Tests

```bash
pip install pytest
pytest
```

Four tests: the tokenizer, the keyword counting, the summary picking and the counts.

## Tech stack

Python 3 with the standard library only (`argparse`, `re`, `collections`). Tests with pytest.

## What I would improve next

The stopword list is a short hard-coded English one and there is no stemming, so "index" and "indexes" count as two different words. A stopword file per language and a `--json` output would make it more useful.
