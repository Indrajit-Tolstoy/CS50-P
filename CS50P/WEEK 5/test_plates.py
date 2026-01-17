from plates import is_valid

def test_length_constraints():
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False
    assert is_valid("AB123") == True

def test_starting_letters():
    assert is_valid("1B234") == False
    assert is_valid("A1234") == False
    assert is_valid("AB123") == True

def test_numbers_position_and_zero_rule():
    assert is_valid("AB012") == False
    assert is_valid("AB12C") == False
    assert is_valid("AB123") == True

def test_alphanumeric_only():
    assert is_valid("AB@12") == False
    assert is_valid("AB-12") == False
    assert is_valid("ABC123") == True

def test_all_letters_valid():
    assert is_valid("ABC") == True
    assert is_valid("ABCDEF") == True
