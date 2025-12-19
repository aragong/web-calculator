"""End-to-end tests for calculator API endpoints."""

from calculator_api.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


class TestCalculatorEndpointsE2E:
    """E2E tests for calculator API - no mocking, real HTTP calls."""

    def test_addition_endpoint(self):
        """Test complete addition flow through API."""
        response = client.post("/v1/public/calculator/add", json={"operands": [10, 5, 3]})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 18.0
        assert data["operation"] == "addition"
        assert data["operands"] == [10, 5, 3]

    def test_subtraction_endpoint(self):
        """Test complete subtraction flow through API."""
        response = client.post("/v1/public/calculator/subtract", json={"operand1": 20, "operand2": 7})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 13.0
        assert data["operation"] == "subtraction"

    def test_multiplication_endpoint(self):
        """Test complete multiplication flow through API."""
        response = client.post("/v1/public/calculator/multiply", json={"operands": [3, 4, 2]})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 24.0
        assert data["operation"] == "multiplication"

    def test_division_endpoint(self):
        """Test complete division flow through API."""
        response = client.post("/v1/public/calculator/divide", json={"operand1": 20, "operand2": 4})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 5.0
        assert data["operation"] == "division"

    def test_power_endpoint(self):
        """Test complete power calculation flow through API."""
        response = client.post("/v1/public/calculator/power", json={"base": 2, "exponent": 3})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 8.0
        assert data["operation"] == "power"

    def test_modulo_endpoint(self):
        """Test complete modulo calculation flow through API."""
        response = client.post("/v1/public/calculator/modulo", json={"operand1": 17, "operand2": 5})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 2.0
        assert data["operation"] == "modulo"

    def test_division_by_zero_error(self):
        """Test error handling for division by zero."""
        response = client.post("/v1/public/calculator/divide", json={"operand1": 10, "operand2": 0})

        assert response.status_code == 400
        data = response.json()
        assert "divide by zero" in data["detail"].lower()

    def test_power_zero_to_zero_error(self):
        """Test error handling for 0^0."""
        response = client.post("/v1/public/calculator/power", json={"base": 0, "exponent": 0})

        assert response.status_code == 400
        data = response.json()
        assert "undefined" in data["detail"].lower()

    def test_addition_with_empty_list_error(self):
        """Test error handling for empty operands list."""
        response = client.post("/v1/public/calculator/add", json={"operands": []})

        assert response.status_code == 422  # Pydantic validation error

    def test_invalid_json_format(self):
        """Test error handling for malformed JSON."""
        response = client.post(
            "/v1/public/calculator/add",
            data="not a json",
            headers={"Content-Type": "application/json"},
        )

        assert response.status_code == 422

    def test_missing_required_field(self):
        """Test error handling when required fields are missing."""
        response = client.post("/v1/public/calculator/divide", json={"operand1": 10})

        assert response.status_code == 422

    def test_chain_operations(self):
        """Test multiple operations in sequence to verify state independence."""
        # First operation
        response1 = client.post("/v1/public/calculator/add", json={"operands": [10, 5]})
        assert response1.status_code == 200
        assert response1.json()["result"] == 15.0

        # Second operation (should be independent)
        response2 = client.post("/v1/public/calculator/multiply", json={"operands": [3, 4]})
        assert response2.status_code == 200
        assert response2.json()["result"] == 12.0

        # Third operation
        response3 = client.post("/v1/public/calculator/subtract", json={"operand1": 20, "operand2": 8})
        assert response3.status_code == 200
        assert response3.json()["result"] == 12.0

    def test_decimal_numbers(self):
        """Test operations with decimal numbers."""
        response = client.post("/v1/public/calculator/add", json={"operands": [1.5, 2.5, 3.0]})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 7.0

    def test_negative_numbers(self):
        """Test operations with negative numbers."""
        response = client.post("/v1/public/calculator/multiply", json={"operands": [-2, 3, -4]})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 24.0

    def test_large_numbers(self):
        """Test operations with large numbers."""
        response = client.post("/v1/public/calculator/add", json={"operands": [1000000, 2000000, 3000000]})

        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 6000000.0
