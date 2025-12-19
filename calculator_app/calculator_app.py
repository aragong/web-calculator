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
    text: str, on_click, variant: str = "number", width: str = "90px"
) -> rx.Component:
    """Create a calculator button component with advanced glassmorphism styling."""
    color_schemes = {
        "number": {
            "bg": "rgba(255, 255, 255, 0.15)",
            "hover_bg": "rgba(255, 255, 255, 0.25)",
            "color": "#FFFFFF",
            "shadow": "0 8px 32px 0 rgba(31, 38, 135, 0.37)",
            "border": "1px solid rgba(255, 255, 255, 0.18)",
        },
        "operator": {
            "bg": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "hover_bg": "linear-gradient(135deg, #764ba2 0%, #667eea 100%)",
            "color": "#FFFFFF",
            "shadow": "0 8px 32px 0 rgba(102, 126, 234, 0.5)",
            "border": "1px solid rgba(255, 255, 255, 0.25)",
        },
        "equals": {
            "bg": "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
            "hover_bg": "linear-gradient(135deg, #f5576c 0%, #f093fb 100%)",
            "color": "#FFFFFF",
            "shadow": "0 8px 32px 0 rgba(245, 87, 108, 0.5)",
            "border": "1px solid rgba(255, 255, 255, 0.25)",
        },
        "clear": {
            "bg": "rgba(255, 255, 255, 0.1)",
            "hover_bg": "rgba(255, 99, 71, 0.4)",
            "color": "#FF6347",
            "shadow": "0 8px 32px 0 rgba(255, 99, 71, 0.3)",
            "border": "1px solid rgba(255, 99, 71, 0.3)",
        },
        "zero": {
            "bg": "rgba(255, 255, 255, 0.15)",
            "hover_bg": "rgba(255, 255, 255, 0.25)",
            "color": "#FFFFFF",
            "shadow": "0 8px 32px 0 rgba(31, 38, 135, 0.37)",
            "border": "1px solid rgba(255, 255, 255, 0.18)",
        },
    }
    
    style = color_schemes.get(variant, color_schemes["number"])
    
    return rx.button(
        text,
        on_click=on_click,
        width=width,
        height="90px",
        font_size="28px",
        font_weight="500",
        color=style["color"],
        background=style["bg"],
        border_radius="20px",
        border=style["border"],
        backdrop_filter="blur(10px)",
        box_shadow=style["shadow"],
        cursor="pointer",
        transition="all 0.3s cubic-bezier(0.4, 0, 0.2, 1)",
        display="flex",
        align_items="center",
        justify_content="center",
        _hover={
            "background": style["hover_bg"],
            "transform": "translateY(-4px) scale(1.02)",
            "box_shadow": f"{style['shadow']}, 0 12px 40px 0 rgba(0, 0, 0, 0.2)",
        },
        _active={
            "transform": "translateY(-1px) scale(0.98)",
            "box_shadow": "0 4px 16px 0 rgba(0, 0, 0, 0.2)",
        },
    )


def index() -> rx.Component:
    """Return main calculator UI component with advanced glassmorphism design."""
    return rx.box(
        rx.center(
            rx.box(
                rx.vstack(
                    # Header with title
                    rx.box(
                        rx.heading(
                            "Calculadora",
                            font_size="28px",
                            font_weight="600",
                            color="rgba(255, 255, 255, 0.95)",
                            letter_spacing="-0.5px",
                            text_align="center",
                        ),
                        width="100%",
                        padding="6",
                        border_bottom="1px solid rgba(255, 255, 255, 0.1)",
                    ),
                    # Display area
                    rx.box(
                        rx.vstack(
                            rx.cond(
                                CalculatorState.show_error,
                                rx.box(
                                    rx.text(
                                        CalculatorState.error_message,
                                        font_size="16px",
                                        color="#FF6B9D",
                                        text_align="right",
                                        font_weight="500",
                                    ),
                                    padding="3",
                                    background="rgba(255, 107, 157, 0.15)",
                                    border_radius="12px",
                                    border="1px solid rgba(255, 107, 157, 0.3)",
                                    backdrop_filter="blur(10px)",
                                    margin_bottom="3",
                                ),
                            ),
                            rx.text(
                                CalculatorState.display,
                                font_size="64px",
                                font_weight="300",
                                text_align="right",
                                color="#FFFFFF",
                                line_height="1.2",
                                overflow="hidden",
                                text_overflow="ellipsis",
                                white_space="nowrap",
                                text_shadow="0 0 20px rgba(255, 255, 255, 0.3)",
                            ),
                            align_items="flex-end",
                            width="100%",
                            spacing="2",
                        ),
                        width="100%",
                        padding="8",
                        min_height="200px",
                        display="flex",
                        align_items="flex-end",
                        background="rgba(255, 255, 255, 0.05)",
                        border_radius="24px",
                        backdrop_filter="blur(10px)",
                        box_shadow="inset 0 2px 10px rgba(0, 0, 0, 0.2)",
                        margin="6",
                    ),
                    # Buttons grid
                    rx.vstack(
                        # Row 1: C, ^, %, ÷
                        rx.hstack(
                            calculator_button("C", CalculatorState.clear, "clear", "90px"),
                            calculator_button("^", lambda: CalculatorState.set_operation("power"), "clear", "90px"),
                            calculator_button("%", lambda: CalculatorState.set_operation("modulo"), "clear", "90px"),
                            calculator_button("÷", lambda: CalculatorState.set_operation("divide"), "operator", "90px"),
                            spacing="3",
                            justify_content="center",
                            width="100%",
                        ),
                        # Row 2: 7, 8, 9, ×
                        rx.hstack(
                            calculator_button("7", lambda: CalculatorState.add_digit("7"), "number", "90px"),
                            calculator_button("8", lambda: CalculatorState.add_digit("8"), "number", "90px"),
                            calculator_button("9", lambda: CalculatorState.add_digit("9"), "number", "90px"),
                            calculator_button("×", lambda: CalculatorState.set_operation("multiply"), "operator", "90px"),
                            spacing="3",
                            justify_content="center",
                            width="100%",
                        ),
                        # Row 3: 4, 5, 6, -
                        rx.hstack(
                            calculator_button("4", lambda: CalculatorState.add_digit("4"), "number", "90px"),
                            calculator_button("5", lambda: CalculatorState.add_digit("5"), "number", "90px"),
                            calculator_button("6", lambda: CalculatorState.add_digit("6"), "number", "90px"),
                            calculator_button("-", lambda: CalculatorState.set_operation("subtract"), "operator", "90px"),
                            spacing="3",
                            justify_content="center",
                            width="100%",
                        ),
                        # Row 4: 1, 2, 3, +
                        rx.hstack(
                            calculator_button("1", lambda: CalculatorState.add_digit("1"), "number", "90px"),
                            calculator_button("2", lambda: CalculatorState.add_digit("2"), "number", "90px"),
                            calculator_button("3", lambda: CalculatorState.add_digit("3"), "number", "90px"),
                            calculator_button("+", lambda: CalculatorState.set_operation("add"), "operator", "90px"),
                            spacing="3",
                            justify_content="center",
                            width="100%",
                        ),
                        # Row 5: 0 (wide), ., =
                        rx.hstack(
                            calculator_button("0", lambda: CalculatorState.add_digit("0"), "zero", "186px"),
                            calculator_button(".", CalculatorState.add_decimal, "number", "90px"),
                            calculator_button("=", CalculatorState.calculate, "equals", "90px"),
                            spacing="3",
                            justify_content="center",
                            width="100%",
                        ),
                        spacing="3",
                        padding="6",
                        width="100%",
                    ),
                    spacing="0",
                    width="100%",
                ),
                width="450px",
                background="rgba(255, 255, 255, 0.08)",
                backdrop_filter="blur(20px)",
                border="1px solid rgba(255, 255, 255, 0.18)",
                border_radius="32px",
                overflow="hidden",
                box_shadow="0 8px 32px 0 rgba(0, 0, 0, 0.37), 0 30px 80px 0 rgba(0, 0, 0, 0.25), inset 0 1px 0 rgba(255, 255, 255, 0.15)",
            ),
            padding="6",
            min_height="100vh",
            display="flex",
            align_items="center",
            justify_content="center",
        ),
        background="linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%)",
        min_height="100vh",
        width="100%",
    )


app = rx.App()
app.add_page(index, route="/", title="Web Calculator")
