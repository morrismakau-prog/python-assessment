#!/usr/bin/env python3
"""pythonAssessment.py - analyse the text of a news article.

The script can:
  * count how many times a specific word is used
  * identify the most common word
  * calculate the average word length
  * count the paragraphs
  * count the sentences

Run it with:  python pythonAssessment.py
"""

import re

# The news article to analyse.
ARTICLE = """
@@ARTICLE@@
"""

# A word is letters/digits, optionally joined by an apostrophe or hyphen
# ("don't", "state-of-the-art"). Surrounding punctuation is not part of it.
WORD_PATTERN = re.compile(r"[A-Za-z0-9]+(?:['\-][A-Za-z0-9]+)*")

# Full stops inside these do not end a sentence: "ACME Inc. unveils...", "U.S.".
PROTECTED_DOTS = re.compile(
    r"(?<![A-Za-z])(?:(?:Inc|Ltd|Co|Corp|Mr|Mrs|Ms|Dr)\.|(?:[A-Za-z]\.){2,})"
)


def get_words(text):
    """Return every word in `text` as a lowercase list, punctuation removed."""
    text = text.replace("\u2019", "'")  # treat a curly apostrophe like a straight one
    return [word.lower() for word in WORD_PATTERN.findall(text)]


def count_specific_word(text, word):
    """Count how many times `word` appears in `text` (whole word, any capitalisation)."""
    target = word.replace("\u2019", "'").strip().lower()
    count = 0
    for found in get_words(text):
        if found == target:
            count += 1
    return count


def identify_most_common_word(text):
    """Return the word used most often in `text` (lowercase), or None if there are no words."""
    counts = {}
    for word in get_words(text):
        counts[word] = counts.get(word, 0) + 1

    most_common = None
    highest = 0
    for word, number in counts.items():
        if number > highest:  # strictly greater, so the first word wins a tie
            most_common = word
            highest = number
    return most_common


def calculate_average_word_length(text):
    """Return the average number of characters per word, as a float."""
    words = get_words(text)
    if len(words) == 0:
        return 0.0
    else:
        total_length = 0
        for word in words:
            total_length += len(word)
        return total_length / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs: blocks separated by one or more blank lines."""
    text = text.strip()
    blocks = re.split(r"\n\s*\n", text)
    if len(blocks) == 1:
        # No blank lines anywhere, so treat every non-empty line as a paragraph.
        blocks = text.splitlines()
    count = 0
    for block in blocks:
        if block.strip():
            count += 1
    # Even empty text counts as one (empty) paragraph, so never return less than 1.
    return max(count, 1)


def count_sentences(text):
    """Return the number of sentences: pieces of text ending in . ! or ?"""
    # Hide the dots in "Inc." / "U.S." so they are not mistaken for sentence ends.
    protected = PROTECTED_DOTS.sub(lambda m: m.group().replace(".", "\0"), text)
    # Split after . ! or ? (and any closing quote) that is followed by whitespace.
    pieces = re.split(r"(?<=[.!?])[\"'\u201d\u2019)]*\s+", protected.strip())
    count = 0
    for piece in pieces:
        if WORD_PATTERN.search(piece):
            count += 1
    # Even empty text counts as one (empty) sentence, so never return less than 1.
    return max(count, 1)


def main():
    article = ARTICLE.strip()

    print("\nNews article analysis")
    print("-" * 40)
    print(f"Most common word:      {identify_most_common_word(article)}")
    print(f"Average word length:   {calculate_average_word_length(article):.2f} characters")
    print(f"Paragraphs:            {count_paragraphs(article)}")
    print(f"Sentences:             {count_sentences(article)}")

    # Let the user count any word, as many times as they like.
    while True:
        try:
            search = input("\nWord to count (press Enter to finish): ").strip()
        except EOFError:  # no keyboard attached, e.g. when run by an automatic grader
            break
        if search == "":
            break
        else:
            print(f"'{search}' is used {count_specific_word(article, search)} time(s).")


if __name__ == "__main__":
    main()
