"""Pydantic models for calculator operations."""

from pydantic import BaseModel, Field


class OperationRequest(BaseModel):
    """Base model for calculator operations."""

    operands: list[float] = Field(..., description="List of numbers for the operation", min_length=1)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"operands": [10, 5, 2]},
                {"operands": [3.14, 2.71]},
            ]
        }
    }


class BinaryOperationRequest(BaseModel):
    """Model for binary operations (operations with exactly 2 operands)."""

    operand1: float = Field(..., description="First operand")
    operand2: float = Field(..., description="Second operand")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"operand1": 10, "operand2": 5},
                {"operand1": 7.5, "operand2": 2.5},
            ]
        }
    }


class PowerOperationRequest(BaseModel):
    """Model for power operation."""

    base: float = Field(..., description="Base number")
    exponent: float = Field(..., description="Exponent to raise base to")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"base": 2, "exponent": 3},
                {"base": 4, "exponent": 0.5},
            ]
        }
    }


class OperationResponse(BaseModel):
    """Response model for calculator operations."""

    result: float = Field(..., description="Result of the calculation")
    operation: str = Field(..., description="Operation performed")
    operands: list[float] | dict[str, float] = Field(..., description="Input operands used")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "result": 17,
                    "operation": "addition",
                    "operands": [10, 5, 2],
                },
                {
                    "result": 5.0,
                    "operation": "division",
                    "operands": {"dividend": 10, "divisor": 2},
                },
            ]
        }
    }
