from math_utils import *


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    try:
        divide(10, 0)
    except ZeroDivisionError:
        pass
    else:
        raise AssertionError("divide should raise ZeroDivisionError for a zero divisor")


def test_square():
    assert square(4) == 16
