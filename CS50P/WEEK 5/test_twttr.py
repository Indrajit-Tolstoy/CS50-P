from twttr import shorten

def test_lower():
    assert shorten("bappa") == "bpp"

def test_upper():
    assert shorten("INDIA") == "ND"

def test_mixed():
    assert shorten("Welcome to India") == "Wlcm t nd"

def test_no_symbol():
    assert shorten("CS50") == "CS50"

def test_empty():
    assert shorten("") == ""

def test_vowel():
    assert shorten("aeiouAEIOU") == ""

def test_consonant():
    assert shorten("rhythm") == "rhythm"

def test_punc():
    assert shorten("love!") == "lv!"
