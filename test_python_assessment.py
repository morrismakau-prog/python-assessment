import re
from pathlib import Path

import pythonAssessment
from pythonAssessment import (
    calculate_average_word_length,
    count_paragraphs,
    count_sentences,
    count_specific_word,
    identify_most_common_word,
)


def test_count_specific_word_ignores_case_and_matches_whole_words_only():
    assert count_specific_word("Apple apple APPLE apples pineapple.", "apple") == 3


def test_count_specific_word_accepts_any_case_for_the_search_word():
    assert count_specific_word("the cat and the hat", "THE") == 2


def test_count_specific_word_missing_word_is_zero():
    assert count_specific_word("nothing to see", "pie") == 0


def test_identify_most_common_word():
    assert identify_most_common_word("The cat and the dog. THE end.") == "the"


def test_most_common_word_tie_goes_to_first_word():
    assert identify_most_common_word("pie cake pie cake") == "pie"


def test_most_common_word_empty_text():
    assert identify_most_common_word("") is None


def test_average_word_length_is_a_float():
    result = calculate_average_word_length("aa bbbb")
    assert result == 3.0
    assert isinstance(result, float)


def test_average_word_length_ignores_punctuation_and_handles_empty():
    assert calculate_average_word_length("Hi, there!") == 3.5
    assert calculate_average_word_length("") == 0.0


def test_count_paragraphs_returns_an_int():
    result = count_paragraphs("One.\n\nTwo.\n\n\nThree.")
    assert result == 3
    assert isinstance(result, int)
    assert count_paragraphs("One.\r\n\r\nTwo.") == 2
    assert count_paragraphs("One.\nTwo.") == 2
    assert count_paragraphs("Just one paragraph. With two sentences.") == 1
    assert count_paragraphs("   \n  ") == 0


def test_count_sentences_returns_an_int():
    result = count_sentences("Hi there. How are you? Fine!")
    assert result == 3
    assert isinstance(result, int)
    assert count_sentences("One sentence only") == 1
    assert count_sentences("") == 0


def test_abbreviations_and_numbers_do_not_end_sentences():
    assert count_sentences("ACME Inc. unveils a machine. It works.") == 2
    assert count_sentences("It costs 3.5 dollars. Cheap.") == 2


def test_sentence_ending_inside_quotes():
    assert count_sentences('He said "Stop." Then he left.') == 2


def test_main_reports_and_loops_until_blank(monkeypatch, capsys):
    monkeypatch.setattr(pythonAssessment, "ARTICLE", "Apple pie is great. Apple pie!\n\nSecond paragraph.")
    answers = iter(["apple", "great", ""])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(answers))
    pythonAssessment.main()
    out = capsys.readouterr().out
    assert "Most common word:      apple" in out
    assert "'apple' is used 2 time(s)." in out
    assert "'great' is used 1 time(s)." in out
    assert "Paragraphs:            2" in out


def test_main_stops_when_there_is_no_keyboard(monkeypatch, capsys):
    def no_input(_prompt=""):
        raise EOFError
    monkeypatch.setattr("builtins.input", no_input)
    pythonAssessment.main()          # must not crash or hang
    assert "News article analysis" in capsys.readouterr().out


def test_script_uses_while_for_and_if_else():
    source = Path(pythonAssessment.__file__).read_text(encoding="utf-8")
    assert re.search(r"^\s*while\s", source, re.M)
    assert re.search(r"^\s*for\s.+\sin\s", source, re.M)
    assert re.search(r"^\s*if\s", source, re.M)
    assert re.search(r"^\s*else\s*:", source, re.M)
