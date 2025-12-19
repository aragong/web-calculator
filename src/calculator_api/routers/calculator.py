"""Calculator router with RESTful endpoints for mathematical operations."""

import logging
from calculator_api.config.env import env
from calculator_api.models.calculator import (
    BinaryOperationRequest,
    OperationRequest,
    OperationResponse,
    PowerOperationRequest,
)
from calculator_lib.services.calculator import add, divide, modulo, multiply, power, subtract
from fastapi import APIRouter, HTTPException, status

logger = logging.getLogger(__name__)

calculator_router = APIRouter(tags=["Calculator"], prefix=env.API_PREFIX + "/calculator")


@calculator_router.post("/add")
async def add_numbers(request: OperationRequest) -> OperationResponse:
    """Sum multiple numbers.

    Calculates the sum of all provided operands.

    **Parameters:**
    - **operands**: List of numbers to add (minimum 1 required)

    **Returns:**
    - Sum of all operands

    **Errors:**
    - **400**: Empty operands list
    - **500**: Unexpected calculation error
    """
    try:
        result = add(request.operands)
        return OperationResponse(result=result, operation="addition", operands=request.operands)

    except ValueError as e:
        logger.error(f"Invalid input for addition: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid input for addition: {e!s}") from e

    except Exception as e:
        logger.exception("Unexpected error during addition")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Failed to perform addition: {e!s}"
        ) from e


@calculator_router.post("/subtract")
async def subtract_numbers(request: BinaryOperationRequest) -> OperationResponse:
    """Subtract two numbers.

    Calculates operand1 - operand2.

    **Parameters:**
    - **operand1**: Number to subtract from (minuend)
    - **operand2**: Number to subtract (subtrahend)

    **Returns:**
    - Result of operand1 - operand2

    **Errors:**
    - **500**: Unexpected calculation error
    """
    try:
        result = subtract(request.operand1, request.operand2)
        return OperationResponse(
            result=result,
            operation="subtraction",
            operands={"minuend": request.operand1, "subtrahend": request.operand2},
        )

    except Exception as e:
        logger.exception("Unexpected error during subtraction")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Failed to perform subtraction: {e!s}"
        ) from e


@calculator_router.post("/multiply")
async def multiply_numbers(request: OperationRequest) -> OperationResponse:
    """Multiply multiple numbers.

    Calculates the product of all provided operands.

    **Parameters:**
    - **operands**: List of numbers to multiply (minimum 1 required)

    **Returns:**
    - Product of all operands

    **Errors:**
    - **400**: Empty operands list
    - **500**: Unexpected calculation error
    """
    try:
        result = multiply(request.operands)
        return OperationResponse(result=result, operation="multiplication", operands=request.operands)

    except ValueError as e:
        logger.error(f"Invalid input for multiplication: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid input for multiplication: {e!s}"
        ) from e

    except Exception as e:
        logger.exception("Unexpected error during multiplication")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Failed to perform multiplication: {e!s}"
        ) from e


@calculator_router.post("/divide")
async def divide_numbers(request: BinaryOperationRequest) -> OperationResponse:
    """Divide two numbers.

    Calculates operand1 / operand2.

    **Parameters:**
    - **operand1**: Number to be divided (dividend)
    - **operand2**: Number to divide by (divisor)

    **Returns:**
    - Result of operand1 / operand2

    **Errors:**
    - **400**: Division by zero
    - **500**: Unexpected calculation error
    """
    try:
        result = divide(request.operand1, request.operand2)
        return OperationResponse(
            result=result,
            operation="division",
            operands={"dividend": request.operand1, "divisor": request.operand2},
        )

    except ValueError as e:
        logger.error(f"Invalid input for division: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid input for division: {e!s}") from e

    except Exception as e:
        logger.exception("Unexpected error during division")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Failed to perform division: {e!s}"
        ) from e


@calculator_router.post("/power")
async def power_calculation(request: PowerOperationRequest) -> OperationResponse:
    """Raise base to exponent power.

    Calculates base ** exponent.

    **Parameters:**
    - **base**: Base number
    - **exponent**: Exponent to raise base to

    **Returns:**
    - Result of base ** exponent

    **Errors:**
    - **400**: Invalid operation (e.g., 0^0, negative base with fractional exponent)
    - **413**: Result too large to represent
    - **500**: Unexpected calculation error
    """
    try:
        result = power(request.base, request.exponent)
        return OperationResponse(
            result=result,
            operation="power",
            operands={"base": request.base, "exponent": request.exponent},
        )

    except ValueError as e:
        logger.error(f"Invalid input for power operation: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid input for power operation: {e!s}"
        ) from e

    except OverflowError as e:
        logger.error(f"Overflow in power operation: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"Result too large: {e!s}",
        ) from e

    except Exception as e:
        logger.exception("Unexpected error during power operation")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Failed to perform power operation: {e!s}"
        ) from e


@calculator_router.post("/modulo")
async def modulo_calculation(request: BinaryOperationRequest) -> OperationResponse:
    """Calculate modulo (remainder) of division.

    Calculates operand1 % operand2.

    **Parameters:**
    - **operand1**: Number to be divided (dividend)
    - **operand2**: Number to divide by (divisor)

    **Returns:**
    - Remainder of operand1 % operand2

    **Errors:**
    - **400**: Modulo by zero
    - **500**: Unexpected calculation error
    """
    try:
        result = modulo(request.operand1, request.operand2)
        return OperationResponse(
            result=result,
            operation="modulo",
            operands={"dividend": request.operand1, "divisor": request.operand2},
        )

    except ValueError as e:
        logger.error(f"Invalid input for modulo operation: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid input for modulo operation: {e!s}"
        ) from e

    except Exception as e:
        logger.exception("Unexpected error during modulo operation")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Failed to perform modulo operation: {e!s}"
        ) from e
