from pathlib import Path

import pytest

from text_analyzer.text_reader import TextReader
from text_analyzer.word_counter import WordCounter
from text_analyzer.statistics_report import StatisticsReport


def test_normalize_keeps_alnum_and_spaces_only():
    tr = TextReader()
    out = tr.normalize("Hello, World!! 123 #$%")
    assert out == "hello world 123"


def test_tokenize_and_filter_stopwords_and_short_words():
    wc = WordCounter()
    # "the" is stopword, "to" is <3 chars, keep "data" and "science"
    freq = wc.analyze("the to data science data")
    assert freq == {"data": 2, "science": 1}


def test_top_n_words_sorting():
    wc = WordCounter()
    freq = {"beta": 2, "alpha": 2, "gamma": 1}
    top2 = wc.getTopNWords(freq, 2)
    # same count => alphabetical
    assert top2 == [("alpha", 2), ("beta", 2)]


def test_words_starting_with_prefix():
    wc = WordCounter()
    freq = {"analysis": 2, "analyze": 1, "banana": 3, "anchor": 1}
    words = wc.getWordsStartingWith(freq, "an")
    assert words == ["analysis", "analyze", "anchor"]



def test_statistics_report_basic():
    freq = {"data": 2, "science": 1}
    rep = StatisticsReport(freq)
    assert rep.total_word_count() == 3
    assert rep.unique_word_count() == 2
    assert rep.longest_word() == "science"
    assert rep.most_frequent_word() == ("data", 2)
    assert rep.average_word_length() == pytest.approx((4 * 2 + 7 * 1) / 3, rel=1e-6)


def test_export_report(tmp_path: Path):
    freq = {"data": 1}
    rep = StatisticsReport(freq)
    text = rep.format_report(top_words=[("data", 1)])
    out_file = tmp_path / "out_report.txt"
    rep.exportReport(out_file, text)

    assert out_file.exists()
    saved = out_file.read_text(encoding="utf-8")
    assert "Text Document Analyzer Report" in saved
    assert "data: 1" in saved
