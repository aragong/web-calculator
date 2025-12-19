"""Unit tests for calculator service operations."""

import pytest
from calculator_lib.services.calculator import add, divide, modulo, multiply, power, subtract


class TestAdd:
    """Tests for addition operation."""

    def test_add_two_numbers(self):
        """Add two positive numbers."""
        result = add([5, 3])
        assert result == 8.0

    def test_add_multiple_numbers(self):
        """Add multiple numbers."""
        result = add([1, 2, 3, 4, 5])
        assert result == 15.0

    def test_add_with_decimals(self):
        """Add decimal numbers."""
        result = add([1.5, 2.5, 3.0])
        assert result == 7.0

    def test_add_with_negatives(self):
        """Add with negative numbers."""
        result = add([10, -5, 3])
        assert result == 8.0

    def test_add_empty_list(self):
        """Add with empty list raises ValueError."""
        with pytest.raises(ValueError, match="Cannot add empty sequence"):
            add([])


class TestSubtract:
    """Tests for subtraction operation."""

    def test_subtract_positive_numbers(self):
        """Subtract two positive numbers."""
        result = subtract(10, 3)
        assert result == 7.0

    def test_subtract_with_decimals(self):
        """Subtract decimal numbers."""
        result = subtract(5.5, 2.5)
        assert result == 3.0

    def test_subtract_negative_result(self):
        """Subtract resulting in negative."""
        result = subtract(3, 10)
        assert result == -7.0

    def test_subtract_with_negatives(self):
        """Subtract with negative numbers."""
        result = subtract(-5, -3)
        assert result == -2.0


class TestMultiply:
    """Tests for multiplication operation."""

    def test_multiply_two_numbers(self):
        """Multiply two positive numbers."""
        result = multiply([5, 3])
        assert result == 15.0

    def test_multiply_multiple_numbers(self):
        """Multiply multiple numbers."""
        result = multiply([2, 3, 4])
        assert result == 24.0

    def test_multiply_with_decimals(self):
        """Multiply decimal numbers."""
        result = multiply([2.5, 4.0])
        assert result == 10.0

    def test_multiply_with_zero(self):
        """Multiply with zero."""
        result = multiply([5, 0, 3])
        assert result == 0.0

    def test_multiply_with_negatives(self):
        """Multiply with negative numbers."""
        result = multiply([-2, 3, -4])
        assert result == 24.0

    def test_multiply_empty_list(self):
        """Multiply with empty list raises ValueError."""
        with pytest.raises(ValueError, match="Cannot multiply empty sequence"):
            multiply([])


class TestDivide:
    """Tests for division operation."""

    def test_divide_positive_numbers(self):
        """Divide two positive numbers."""
        result = divide(10, 2)
        assert result == 5.0

    def test_divide_with_decimals(self):
        """Divide decimal numbers."""
        result = divide(7.5, 2.5)
        assert result == 3.0

    def test_divide_with_remainder(self):
        """Divide with remainder."""
        result = divide(7, 2)
        assert result == 3.5

    def test_divide_by_zero(self):
        """Divide by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_divide_negative_numbers(self):
        """Divide negative numbers."""
        result = divide(-10, 2)
        assert result == -5.0


class TestPower:
    """Tests for power operation."""

    def test_power_positive_integers(self):
        """Raise to positive integer power."""
        result = power(2, 3)
        assert result == 8.0

    def test_power_square_root(self):
        """Calculate square root using power."""
        result = power(4, 0.5)
        assert result == 2.0

    def test_power_zero_exponent(self):
        """Any number to power 0 is 1."""
        result = power(5, 0)
        assert result == 1.0

    def test_power_one_exponent(self):
        """Any number to power 1 is itself."""
        result = power(7, 1)
        assert result == 7.0

    def test_power_negative_exponent(self):
        """Calculate with negative exponent."""
        result = power(2, -2)
        assert result == 0.25

    def test_power_zero_base(self):
        """Zero to positive power is 0."""
        result = power(0, 5)
        assert result == 0.0

    def test_power_zero_to_zero(self):
        """Zero to zero power raises ValueError."""
        with pytest.raises(ValueError, match="0\\^0 is undefined"):
            power(0, 0)

    def test_power_negative_base_fractional_exponent(self):
        """Negative base with fractional exponent raises ValueError."""
        with pytest.raises(ValueError, match="Cannot raise negative base"):
            power(-4, 0.5)


class TestModulo:
    """Tests for modulo operation."""

    def test_modulo_positive_numbers(self):
        """Calculate modulo with positive numbers."""
        result = modulo(10, 3)
        assert result == 1.0

    def test_modulo_exact_division(self):
        """Modulo with exact division."""
        result = modulo(10, 5)
        assert result == 0.0

    def test_modulo_with_decimals(self):
        """Calculate modulo with decimals."""
        result = modulo(7.5, 2.5)
        assert result == pytest.approx(0.0)

    def test_modulo_by_zero(self):
        """Modulo by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot calculate modulo with divisor zero"):
            modulo(10, 0)

    def test_modulo_negative_dividend(self):
        """Modulo with negative dividend."""
        result = modulo(-10, 3)
        assert result == 2.0
