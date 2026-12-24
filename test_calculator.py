from calculator import add, subtract ,multiple

def test_add():
    assert add(5, 3) == 8

def test_add_negative_numbers():
    assert add(-5, -3) == -8

def test_add_zero():
    assert add(5, 0) == 5

def test_subtract():
    assert subtract(10, 4) == 6

def test_subtract_negative_numbers():
    assert subtract(-5, -3) == -2

def test_subtract_zero():
    assert subtract(5, 0) == 5

def test_multiple():
    assert multiple(5, 3) == 15

import pytest

def test_subtract_rejects_string():
    with pytest.raises(TypeError):
        subtract("10", 5)

def test_subtract_rejects_boolean():
    with pytest.raises(TypeError):
        subtract(True, 5)