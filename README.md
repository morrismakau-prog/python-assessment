# News Article Text Analyzer

`pythonAssessment.py` analyses the text of a news article for an NLP startup
project. The article is stored inside the script as `ARTICLE`, so the file works
on its own.

## Features

- `count_specific_word(text, word)`: how many times a word is used (any capitalisation, whole words only).
- `identify_most_common_word(text)`: the word used most often.
- `calculate_average_word_length(text)`: average characters per word, as a float.
- `count_paragraphs(text)`: number of paragraphs (blocks separated by blank lines).
- `count_sentences(text)`: number of sentences (handles "Inc.", "U.S." and decimals such as 3.5).

## Installation

```bash
git clone <this repository>
cd python-assessment
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install pytest             # only needed for the tests
```

## Usage

```bash
python pythonAssessment.py
```

The script prints the most common word, the average word length, the number of
paragraphs and the number of sentences. Then it asks for words to count. Type a
word to see how many times it is used, and press Enter on an empty line to finish.

![Program output](docs/screenshot.png)

You can also use the functions in your own code:

```python
from pythonAssessment import count_specific_word

count_specific_word("Apple pie and apple tart", "apple")   # 2
```

## Assumptions

- Words are letters and digits, optionally joined by an apostrophe or hyphen.
- The most common word includes everyday words such as "the" and "a", and is returned in lowercase.
- A headline without an ending full stop is not counted as a separate sentence,
  but it is counted as a paragraph if a blank line follows it.

## Running the tests

```bash
python -m pytest
```
