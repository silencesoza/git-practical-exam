from calculator import add

def test_add():
    assert add(5, 3) == 8

def test_add_negative_numbers():
    assert add(-5, -3) == -8

def test_add_zero():
    assert add(5, 0) == 5
