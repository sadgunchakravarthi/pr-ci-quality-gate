import pytest

from app import add, divide, multiply, power, subtract, validate_number


def test_add_two_numbers():
    assert add(2, 3) == 5


def test_subtract_two_numbers():
    assert subtract(10, 4) == 6


def test_multiply_two_numbers():
    assert multiply(6, 7) == 42


def test_power_two_numbers():
    assert power(2, 3) == 8


def test_divide_two_numbers():
    assert divide(20, 4) == 5


def test_divide_by_zero_raises_error():
    with pytest.raises(ValueError, match="cannot divide by zero"):
        divide(10, 0)


def test_validate_number_rejects_text():
    with pytest.raises(TypeError, match="value must be a number"):
        validate_number("10")
