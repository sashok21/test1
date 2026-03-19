import pytest

from math_operations import add, multiply, divide, power, square_root, factorial, is_float
from string_operations import capitalize_name, contains_substring, is_palindrome

def test_add():
    assert add(5, 3) == 8

def test_multiply():
    assert multiply(4, 3) == 12

def test_divide():
    assert divide(10, 2) == 5.0
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)

def test_power():
    assert power(2, 3) == 8

def test_square_root():
    assert square_root(16) == 4.0
    with pytest.raises(ValueError, match="Cannot calculate square root of a negative number"):
        square_root(-1)

def test_factorial():
    assert factorial(5) == 120
    with pytest.raises(ValueError, match="Cannot calculate factorial of a negative number"):
        factorial(-5)

def test_is_float():
    assert is_float(5.5) is True
    assert is_float(5) is False


def test_capitalize_name():
    assert capitalize_name("olena") == "Olena"

def test_contains_substring():
    assert contains_substring("Hello World", "World") is True
    assert contains_substring("Hello World", "Python") is False

def test_is_palindrome():
    assert is_palindrome("radar") is True
    assert is_palindrome("hello") is False