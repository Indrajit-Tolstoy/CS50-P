from um import count

def test_single_um():
    assert count("hello, um, world") == 1

def test_multiple_ums():
    assert count("um um um") == 3
    assert count("Um, um, UM!") == 3

def test_embedded_um():
    assert count("yummy") == 0
    assert count("umbrella") == 0
    assert count("album") == 0

def test_mixed_text():
    assert count("Um... I said um, not yum.") == 2
    assert count("UM? Um. um!") == 3

def test_no_um():
    assert count("hello world") == 0
    assert count("hmm hmm hmm") == 0
