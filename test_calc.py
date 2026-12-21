from calc import add, subtract, power

def test_add():
    assert add(2,3) == 5

def test_subtract():
    assert subtract(5,2) == 3

def test_power():
    assert power(2,3) == 8
