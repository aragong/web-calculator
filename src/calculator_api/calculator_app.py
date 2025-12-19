"""Web calculator frontend using Reflex framework."""

import httpx
import reflex as rx

API_BASE_URL = "http://localhost:8000/v1/public/calculator"


class CalculatorState(rx.State):
    """State management for calculator application."""

    display: str = "0"
    current_operation: str = ""
    operands: list[float] = []
    error_message: str = ""
    show_error: bool = False

    def add_digit(self, digit: str) -> None:
        """Add digit to display."""
        if self.display == "0" or self.show_error:
            self.display = digit
            self.show_error = False
            self.error_message = ""
        else:
            self.display += digit

    def add_decimal(self) -> None:
        """Add decimal point to display."""
        if "." not in self.display:
            self.display += "."

    def clear(self) -> None:
        """Clear calculator display and state."""
        self.display = "0"
        self.current_operation = ""
        self.operands = []
        self.error_message = ""
        self.show_error = False

    def set_operation(self, operation: str) -> None:
        """Set current operation and store operand."""
        try:
            value = float(self.display)
            self.operands.append(value)
            self.current_operation = operation
            self.display = "0"
        except ValueError:
            self.error_message = "Invalid number"
            self.show_error = True

    async def calculate(self) -> None:
        """Perform calculation by calling API."""
        try:
            current_value = float(self.display)

            if not self.current_operation:
                return

            # Prepare request based on operation type
            if self.current_operation in ["add", "multiply"]:
                # Multi-operand operations
                self.operands.append(current_value)
                payload = {"operands": self.operands}
            elif self.current_operation == "power":
                # Power operation with specific keys
                payload = {"base": self.operands[0], "exponent": current_value}
            else:
                # Binary operations (subtract, divide, modulo)
                payload = {"operand1": self.operands[0], "operand2": current_value}

            # Call API
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{API_BASE_URL}/{self.current_operation}",
                    json=payload,
                    timeout=10.0,
                )

                if response.status_code == 200:
                    result = response.json()
                    self.display = str(result["result"])
                    self.operands = []
                    self.current_operation = ""
                else:
                    error_data = response.json()
                    self.error_message = error_data.get("detail", "Calculation error")
                    self.show_error = True

        except ValueError:
            self.error_message = "Invalid number"
            self.show_error = True
        except httpx.TimeoutException:
            self.error_message = "API timeout"
            self.show_error = True
        except Exception as e:
            self.error_message = f"Error: {e!s}"
            self.show_error = True


def calculator_button(
    text: str,
    on_click,
    color: str = "gray",
    width: str = "80px",
) -> rx.Component:
    """Create a calculator button component."""
    return rx.button(
        text,
        on_click=on_click,
        width=width,
        height="60px",
        font_size="20px",
        font_weight="bold",
        color_scheme=color,
    )


def index() -> rx.Component:
    """Main calculator UI component."""
    return rx.center(
        rx.vstack(
            rx.heading("Web Calculator", size="9", margin_bottom="20px"),
            rx.box(
                rx.text(
                    CalculatorState.display,
                    font_size="32px",
                    font_weight="bold",
                    text_align="right",
                    padding="20px",
                    width="100%",
                    height="80px",
                    background_color="gray.100",
                    border_radius="md",
                ),
                width="340px",
            ),
            rx.cond(
                CalculatorState.show_error,
                rx.callout(
                    CalculatorState.error_message,
                    icon="triangle_alert",
                    color_scheme="red",
                    size="1",
                    width="340px",
                    margin_top="10px",
                ),
            ),
            rx.vstack(
                # Row 1: Clear and operations
                rx.hstack(
                    calculator_button("C", CalculatorState.clear, "red", "170px"),
                    calculator_button("÷", lambda: CalculatorState.set_operation("divide"), "blue"),
                    calculator_button("×", lambda: CalculatorState.set_operation("multiply"), "blue"),
                    spacing="10px",
                ),
                # Row 2: 7, 8, 9, -
                rx.hstack(
                    calculator_button("7", lambda: CalculatorState.add_digit("7")),
                    calculator_button("8", lambda: CalculatorState.add_digit("8")),
                    calculator_button("9", lambda: CalculatorState.add_digit("9")),
                    calculator_button("-", lambda: CalculatorState.set_operation("subtract"), "blue"),
                    spacing="10px",
                ),
                # Row 3: 4, 5, 6, +
                rx.hstack(
                    calculator_button("4", lambda: CalculatorState.add_digit("4")),
                    calculator_button("5", lambda: CalculatorState.add_digit("5")),
                    calculator_button("6", lambda: CalculatorState.add_digit("6")),
                    calculator_button("+", lambda: CalculatorState.set_operation("add"), "blue"),
                    spacing="10px",
                ),
                # Row 4: 1, 2, 3, ^
                rx.hstack(
                    calculator_button("1", lambda: CalculatorState.add_digit("1")),
                    calculator_button("2", lambda: CalculatorState.add_digit("2")),
                    calculator_button("3", lambda: CalculatorState.add_digit("3")),
                    calculator_button("^", lambda: CalculatorState.set_operation("power"), "blue"),
                    spacing="10px",
                ),
                # Row 5: 0, ., %, =
                rx.hstack(
                    calculator_button("0", lambda: CalculatorState.add_digit("0")),
                    calculator_button(".", CalculatorState.add_decimal),
                    calculator_button("%", lambda: CalculatorState.set_operation("modulo"), "blue"),
                    calculator_button("=", CalculatorState.calculate, "green"),
                    spacing="10px",
                ),
                spacing="10px",
                margin_top="20px",
            ),
            spacing="10px",
        ),
        padding_top="80px",
        min_height="100vh",
        background="linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
    )


# App configuration
app = rx.App(
    theme=rx.theme(
        appearance="light",
        accent_color="violet",
    )
)
app.add_page(index, route="/", title="Web Calculator")
