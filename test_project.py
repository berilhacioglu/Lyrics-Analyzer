import pytest
from project import (
    clean_lyrics,
    count_total_words,
    count_unique_words,
    count_top_words,
    calculate_lexical_diversity,
    longest_word,
    shortest_word,
    analyze_mood,
    average_words_per_line,
    find_repeated_lines,
    analyze_lyrics,
)


def test_clean_lyrics():
    assert clean_lyrics("Hello, World!") == "hello world"
    assert clean_lyrics("[Chorus]\nYeah! I say hello.") == "yeah i say hello"
    assert clean_lyrics("") == ""
    assert clean_lyrics(None) == ""


def test_count_total_words():
    assert count_total_words("hello world python") == 3
    assert count_total_words("hello") == 1
    assert count_total_words("") == 0


def test_count_unique_words():
    assert count_unique_words("hello world hello python") == 3
    assert count_unique_words("repeat repeat repeat") == 1
    assert count_unique_words("") == 0


def test_count_top_words():
    text = "dance and dance is love dance love"
    result = count_top_words(text, n=2)
    assert result == [("dance", 3), ("love", 2)]
    assert count_top_words("", n=3) == []


def test_calculate_lexical_diversity():
    assert calculate_lexical_diversity("one two three four") == 100.0
    assert calculate_lexical_diversity("hello hello world world") == 50.0
    assert calculate_lexical_diversity("") == 0.0


def test_longest_word():
    assert longest_word("apple banana elephant") == "elephant"
    assert longest_word("") == ""


def test_shortest_word():
    assert shortest_word("a elephant cat banana") == "cat"
    assert shortest_word("a I") == ""
    assert shortest_word("") == ""


def test_analyze_mood():
    assert analyze_mood("love happy sunshine beautiful") == "Positive"
    assert analyze_mood("cry dark pain broken") == "Negative"
    assert analyze_mood("the car is blue") == "Neutral"
    assert analyze_mood("") == ""


def test_average_words_per_line():
    lyrics = "Hello world\nThis is a test line\nGoodbye"
    assert average_words_per_line(lyrics) == pytest.approx(2.666, abs=1e-2)
    assert average_words_per_line("") == 0.0


def test_find_repeated_lines():
    lyrics = "Hello world\nHello world\nThis is new\nHello world"
    expected = [{"line": "hello world", "amount": 3}]
    assert find_repeated_lines(lyrics) == expected

    assert find_repeated_lines("Line one\nLine two") == []
    assert find_repeated_lines("") == []


def test_analyze_lyrics():
    sample_lyrics = "Love is sweet\nLove is sweet"
    analysis = analyze_lyrics(sample_lyrics)

    assert isinstance(analysis, dict)
    assert analysis["total_words"] == 6
    assert analysis["unique_words"] == 3
    assert analysis["mood"] == "Positive"
    assert len(analysis["repeated_lines"]) == 1
