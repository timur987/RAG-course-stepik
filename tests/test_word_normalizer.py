# import pytest

from rag_course_stepik.word_normalizer import extract_words

def test_extract_words():
    text = "   Карл  у Клары   украл  кораллы  , а  Клара  у     Карла  украла кларнет   "
    assert extract_words(text) == {"карл", "карла", "клара", "украсть", "коралл", "кларнет"}
