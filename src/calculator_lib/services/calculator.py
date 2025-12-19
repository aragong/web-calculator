"""Calculator service with basic mathematical operations.

This module provides core calculator functionality following KISS principle.
All operations include proper validation and error handling.
"""

from collections.abc import Sequence


def add(operands: Sequence[float]) -> float:
    """Sum multiple numbers.

    Args:
        operands: Sequence of numbers to add (list, tuple, etc.)

    Returns:
        Sum of all operands

    Raises:
        ValueError: If operands is empty

    Examples:
        >>> add([1, 2, 3])
        6.0
        >>> add([5.5, 2.5])
        8.0
    """
    if not operands:
        raise ValueError("Cannot add empty sequence of operands")

    return sum(operands)


def subtract(minuend: float, subtrahend: float) -> float:
    """Subtract two numbers.

    Args:
        minuend: Number to subtract from
        subtrahend: Number to subtract

    Returns:
        Result of minuend - subtrahend

    Examples:
        >>> subtract(10, 3)
        7.0
        >>> subtract(5.5, 2.5)
        3.0
    """
    return minuend - subtrahend


def multiply(operands: Sequence[float]) -> float:
    """Multiply multiple numbers.

    Args:
        operands: Sequence of numbers to multiply

    Returns:
        Product of all operands

    Raises:
        ValueError: If operands is empty

    Examples:
        >>> multiply([2, 3, 4])
        24.0
        >>> multiply([5, 0.5])
        2.5
    """
    if not operands:
        raise ValueError("Cannot multiply empty sequence of operands")

    result = 1.0
    for operand in operands:
        result *= operand
    return result


def divide(dividend: float, divisor: float) -> float:
    """Divide two numbers.

    Args:
        dividend: Number to be divided
        divisor: Number to divide by

    Returns:
        Result of dividend / divisor

    Raises:
        ValueError: If divisor is zero

    Examples:
        >>> divide(10, 2)
        5.0
        >>> divide(7, 2)
        3.5
    """
    if divisor == 0:
        raise ValueError("Cannot divide by zero")

    return dividend / divisor


def power(base: float, exponent: float) -> float:
    """Raise base to exponent power.

    Args:
        base: Base number
        exponent: Exponent to raise to

    Returns:
        Result of base ** exponent

    Raises:
        ValueError: If operation results in invalid calculation (e.g., 0^0)
        OverflowError: If result is too large to represent

    Examples:
        >>> power(2, 3)
        8.0
        >>> power(5, 2)
        25.0
        >>> power(4, 0.5)
        2.0
    """
    # Handle special case of 0^0
    if base == 0 and exponent == 0:
        raise ValueError("0^0 is undefined")

    # Handle negative base with fractional exponent
    if base < 0 and not exponent.is_integer():
        raise ValueError(f"Cannot raise negative base {base} to fractional exponent {exponent}")

    try:
        result = base**exponent
    except OverflowError as e:
        raise OverflowError(f"Result of {base}^{exponent} is too large to represent") from e

    return result


def modulo(dividend: float, divisor: float) -> float:
    """Calculate modulo (remainder) of division.

    Args:
        dividend: Number to be divided
        divisor: Number to divide by

    Returns:
        Remainder of dividend % divisor

    Raises:
        ValueError: If divisor is zero

    Examples:
        >>> modulo(10, 3)
        1.0
        >>> modulo(15, 4)
        3.0
    """
    if divisor == 0:
        raise ValueError("Cannot calculate modulo with divisor zero")

    return dividend % divisor
