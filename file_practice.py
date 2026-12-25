
from calculator import minus, add , multi 


def test_minus():
    assert minus(10, 3) == 7

def test_add():
    assert add(4, 6) == 10
def test_multi():
    assert multi(3, 4) == 12
    

def test_multi_zero():
    assert multi(0, 4) == 0