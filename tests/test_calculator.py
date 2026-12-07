
from calculator import addition


def test_addition_positive_numbers():
    assert addition(2, 3) == 5


def test_addition_negative_numbers():
    assert addition(-2, -3) == -5


def test_addition_with_zero():
    assert addition(5, 0) == 5


def test_addition_decimal_numbers():
    assert addition(2.5, 1.5) == 4.0
