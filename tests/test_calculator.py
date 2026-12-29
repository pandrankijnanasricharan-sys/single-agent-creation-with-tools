import pytest

from tools.calculator import calculate


def test_basic_expression():
    assert calculate("(1250 * 0.18) + 1250") == "Result: 1475.0"


def test_integer_expression():
    assert calculate("10 + 5 * 2") == "Result: 20"


def test_division_by_zero():
    assert "division by zero" in calculate("10 / 0").lower()


def test_rejects_python_code():
    assert calculate("__import__('os').system('whoami')").startswith("Error:")


def test_power_limit():
    assert calculate("2 ** 100") == "Error: Power operation is too large."
