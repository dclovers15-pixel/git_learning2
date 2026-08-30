from calculater2 import squared
import pytest

def test_pozitive():
    assert squared(2) == 4
    assert squared(1.5) == 2.25

def test_negative():
    assert squared(-3) == -9
def test_zero ():
    assert squared(0) == 0
    
def test_str():
    with pytest.raises(TypeError):
         squared("cat")