"""Web calculator frontend using Reflex framework."""

import httpx
import reflex as rx
from datetime import datetime
from pydantic import BaseModel

API_BASE_URL = "http://localhost:8000/v1/public/calculator"


class HistoryEntry(BaseModel):
    """History entry model."""
    expression: str
    result: str
    timestamp: str


class CalculatorState(rx.State):
    """State management for calculator application."""

    display: str = "0"
    current_operation: str = ""
    operands: list[float] = []
    error_message: str = ""
    show_error: bool = False
    history: list[HistoryEntry] = []
    show_history: bool = False
    previous_value: str = ""

    def add_digit(self, digit: str) -> None:
        """Add digit to display."""
        if self.display == "0" or self.show_error:
            self.display = digit
            self.show_error = False
            self.error_message = ""
        else:
            if len(self.display) < 12:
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
        self.previous_value = ""

    def clear_history(self) -> None:
        """Clear calculation history."""
        self.history = []

    def toggle_history(self) -> None:
        """Toggle history panel visibility."""
        self.show_history = not self.show_history

    def backspace(self) -> None:
        """Remove last digit from display."""
        if len(self.display) > 1:
            self.display = self.display[:-1]
        else:
            self.display = "0"

    def set_operation(self, operation: str) -> None:
        """Set current operation and store operand."""
        try:
            value = float(self.display)
            self.operands.append(value)
            self.current_operation = operation
            self.previous_value = self.display
            self.display = "0"
        except ValueError:
            self.error_message = "Número inválido"
            self.show_error = True

    def _get_operation_symbol(self, operation: str) -> str:
        """Get operation symbol for display."""
        symbols = {
            "add": "+",
            "subtract": "-",
            "multiply": "×",
            "divide": "÷",
            "power": "^",
            "modulo": "%"
        }
        return symbols.get(operation, operation)

    async def calculate(self) -> None:
        """Perform calculation by calling API."""
        try:
            current_value = float(self.display)

            if not self.current_operation:
                return

            # Build expression for history
            operation_symbol = self._get_operation_symbol(self.current_operation)
            if self.current_operation in ["add", "multiply"]:
                expression = f"{self.previous_value} {operation_symbol} {current_value}"
            else:
                expression = f"{self.operands[0]} {operation_symbol} {current_value}"

            # Prepare request based on operation type
            if self.current_operation in ["add", "multiply"]:
                self.operands.append(current_value)
                payload = {"operands": self.operands}
            elif self.current_operation == "power":
                payload = {"base": self.operands[0], "exponent": current_value}
            else:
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
                    result_value = str(result["result"])
                    self.display = result_value
                    
                    # Add to history
                    self.history.insert(0, HistoryEntry(
                        expression=expression,
                        result=result_value,
                        timestamp=datetime.now().strftime("%H:%M:%S")
                    ))
                    
                    self.operands = []
                    self.current_operation = ""
                    self.previous_value = ""
                else:
                    error_data = response.json()
                    self.error_message = error_data.get("detail", "Error de cálculo")
                    self.show_error = True

        except ValueError:
            self.error_message = "Número inválido"
            self.show_error = True
        except httpx.TimeoutException:
            self.error_message = "Timeout de API"
            self.show_error = True
        except Exception as e:
            self.error_message = f"Error: {e!s}"
            self.show_error = True


def calculator_button(
    text: str, on_click, variant: str = "number", width: str = "80px", icon: str = None
) -> rx.Component:
    """Create a calculator button component with modern neomorphic styling."""
    color_schemes = {
        "number": {
            "bg": "#2d2d3a",
            "hover_bg": "#363647",
            "color": "#ffffff",
            "shadow": "0 4px 15px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.1)",
            "hover_shadow": "0 6px 20px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.15)",
        },
        "operator": {
            "bg": "linear-gradient(145deg, #5e63ff, #4a4eff)",
            "hover_bg": "linear-gradient(145deg, #4a4eff, #5e63ff)",
            "color": "#ffffff",
            "shadow": "0 4px 20px rgba(94, 99, 255, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.2)",
            "hover_shadow": "0 6px 25px rgba(94, 99, 255, 0.6), inset 0 1px 0 rgba(255, 255, 255, 0.3)",
        },
        "equals": {
            "bg": "linear-gradient(145deg, #00d9ff, #00b8d4)",
            "hover_bg": "linear-gradient(145deg, #00b8d4, #00d9ff)",
            "color": "#ffffff",
            "shadow": "0 4px 20px rgba(0, 217, 255, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.2)",
            "hover_shadow": "0 6px 25px rgba(0, 217, 255, 0.6), inset 0 1px 0 rgba(255, 255, 255, 0.3)",
        },
        "clear": {
            "bg": "#ff4757",
            "hover_bg": "#ff3838",
            "color": "#ffffff",
            "shadow": "0 4px 20px rgba(255, 71, 87, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.2)",
            "hover_shadow": "0 6px 25px rgba(255, 71, 87, 0.6), inset 0 1px 0 rgba(255, 255, 255, 0.3)",
        },
        "function": {
            "bg": "#1e1e2e",
            "hover_bg": "#252535",
            "color": "#00d9ff",
            "shadow": "0 4px 15px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.05)",
            "hover_shadow": "0 6px 20px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.1)",
        },
    }
    
    style = color_schemes.get(variant, color_schemes["number"])
    
    return rx.button(
        text,
        on_click=on_click,
        width=width,
        height="80px",
        font_size="24px",
        font_weight="600",
        color=style["color"],
        background=style["bg"],
        border_radius="16px",
        border="none",
        box_shadow=style["shadow"],
        cursor="pointer",
        transition="all 0.2s cubic-bezier(0.4, 0, 0.2, 1)",
        display="flex",
        align_items="center",
        justify_content="center",
        user_select="none",
        _hover={
            "background": style["hover_bg"],
            "transform": "translateY(-2px)",
            "box_shadow": style["hover_shadow"],
        },
        _active={
            "transform": "translateY(0px) scale(0.96)",
            "box_shadow": style["shadow"],
        },
    )


def history_item(entry: HistoryEntry) -> rx.Component:
    """Create a history item component."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(
                    entry.expression,
                    font_size="14px",
                    color="#a0a0b0",
                    font_weight="400",
                ),
                rx.spacer(),
                rx.text(
                    entry.timestamp,
                    font_size="11px",
                    color="#606070",
                ),
                width="100%",
                align_items="center",
            ),
            rx.text(
                f"= {entry.result}",
                font_size="16px",
                color="#ffffff",
                font_weight="600",
            ),
            align_items="flex-start",
            spacing="1",
            width="100%",
        ),
        padding="12px",
        background="rgba(255, 255, 255, 0.03)",
        border_radius="12px",
        border="1px solid rgba(255, 255, 255, 0.05)",
        margin_bottom="8px",
        transition="all 0.2s",
        _hover={
            "background": "rgba(255, 255, 255, 0.05)",
            "border_color": "rgba(255, 255, 255, 0.1)",
        },
    )


def index() -> rx.Component:
    """Return main calculator UI component with modern dark theme design."""
    return rx.box(
        rx.hstack(
            # Main calculator
            rx.center(
                rx.box(
                    rx.vstack(
                        # Header with title and history toggle
                        rx.hstack(
                            rx.heading(
                                "Calculadora Pro",
                                font_size="24px",
                                font_weight="700",
                                color="#ffffff",
                                letter_spacing="-0.5px",
                            ),
                            rx.spacer(),
                            rx.button(
                                rx.icon(tag="clock", size=20),
                                on_click=CalculatorState.toggle_history,
                                background=rx.cond(CalculatorState.show_history, "#5e63ff", "rgba(255, 255, 255, 0.05)"),
                                border="none",
                                border_radius="12px",
                                padding="10px",
                                cursor="pointer",
                                transition="all 0.2s",
                                _hover={
                                    "background": "#5e63ff",
                                    "transform": "scale(1.05)",
                                },
                            ),
                            width="100%",
                            align_items="center",
                            padding="20px",
                        ),
                        # Display area
                        rx.box(
                            rx.vstack(
                                # Operation preview
                                rx.cond(
                                    CalculatorState.previous_value != "",
                                    rx.text(
                                        f"{CalculatorState.previous_value} {CalculatorState.current_operation}",
                                        font_size="18px",
                                        color="#606070",
                                        text_align="right",
                                        font_weight="400",
                                    ),
                                    rx.box(height="18px"),
                                ),
                                # Error message
                                rx.cond(
                                    CalculatorState.show_error,
                                    rx.box(
                                        rx.hstack(
                                            rx.icon(tag="circle_alert", size=16, color="#ff4757"),
                                            rx.text(
                                                CalculatorState.error_message,
                                                font_size="14px",
                                                color="#ff4757",
                                                font_weight="500",
                                            ),
                                            spacing="2",
                                            align_items="center",
                                        ),
                                        padding="12px",
                                        background="rgba(255, 71, 87, 0.1)",
                                        border_radius="12px",
                                        border="1px solid rgba(255, 71, 87, 0.3)",
                                        margin_bottom="8px",
                                    ),
                                ),
                                # Main display
                                rx.text(
                                    CalculatorState.display,
                                    font_size="56px",
                                    font_weight="300",
                                    text_align="right",
                                    color="#ffffff",
                                    line_height="1.1",
                                    overflow="hidden",
                                    text_overflow="ellipsis",
                                    white_space="nowrap",
                                ),
                                align_items="flex-end",
                                width="100%",
                                spacing="2",
                            ),
                            width="100%",
                            padding="24px",
                            min_height="180px",
                            display="flex",
                            align_items="flex-end",
                            background="#1e1e2e",
                            border_radius="20px",
                            box_shadow="inset 0 2px 10px rgba(0, 0, 0, 0.3)",
                            margin_x="20px",
                        ),
                        # Buttons grid
                        rx.vstack(
                            # Row 1: C, ⌫, ^, %
                            rx.hstack(
                                calculator_button("C", CalculatorState.clear, "clear", "80px"),
                                calculator_button("⌫", CalculatorState.backspace, "function", "80px"),
                                calculator_button("^", lambda: CalculatorState.set_operation("power"), "function", "80px"),
                                calculator_button("%", lambda: CalculatorState.set_operation("modulo"), "function", "80px"),
                                spacing="3",
                                justify_content="center",
                                width="100%",
                            ),
                            # Row 2: 7, 8, 9, ÷
                            rx.hstack(
                                calculator_button("7", lambda: CalculatorState.add_digit("7"), "number", "80px"),
                                calculator_button("8", lambda: CalculatorState.add_digit("8"), "number", "80px"),
                                calculator_button("9", lambda: CalculatorState.add_digit("9"), "number", "80px"),
                                calculator_button("÷", lambda: CalculatorState.set_operation("divide"), "operator", "80px"),
                                spacing="3",
                                justify_content="center",
                                width="100%",
                            ),
                            # Row 3: 4, 5, 6, ×
                            rx.hstack(
                                calculator_button("4", lambda: CalculatorState.add_digit("4"), "number", "80px"),
                                calculator_button("5", lambda: CalculatorState.add_digit("5"), "number", "80px"),
                                calculator_button("6", lambda: CalculatorState.add_digit("6"), "number", "80px"),
                                calculator_button("×", lambda: CalculatorState.set_operation("multiply"), "operator", "80px"),
                                spacing="3",
                                justify_content="center",
                                width="100%",
                            ),
                            # Row 4: 1, 2, 3, -
                            rx.hstack(
                                calculator_button("1", lambda: CalculatorState.add_digit("1"), "number", "80px"),
                                calculator_button("2", lambda: CalculatorState.add_digit("2"), "number", "80px"),
                                calculator_button("3", lambda: CalculatorState.add_digit("3"), "number", "80px"),
                                calculator_button("-", lambda: CalculatorState.set_operation("subtract"), "operator", "80px"),
                                spacing="3",
                                justify_content="center",
                                width="100%",
                            ),
                            # Row 5: 0, ., =
                            rx.hstack(
                                calculator_button("0", lambda: CalculatorState.add_digit("0"), "number", "172px"),
                                calculator_button(".", CalculatorState.add_decimal, "number", "80px"),
                                calculator_button("=", CalculatorState.calculate, "equals", "80px"),
                                spacing="3",
                                justify_content="center",
                                width="100%",
                            ),
                            spacing="3",
                            padding="20px",
                            width="100%",
                        ),
                        spacing="0",
                        width="100%",
                    ),
                    width="420px",
                    background="#17171f",
                    border="1px solid rgba(255, 255, 255, 0.05)",
                    border_radius="28px",
                    overflow="hidden",
                    box_shadow="0 20px 60px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(255, 255, 255, 0.05) inset",
                ),
                flex="1",
                padding="20px",
                min_height="100vh",
                display="flex",
                align_items="center",
                justify_content="center",
            ),
            # History panel
            rx.cond(
                CalculatorState.show_history,
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.heading(
                                "Historial",
                                font_size="20px",
                                font_weight="700",
                                color="#ffffff",
                            ),
                            rx.spacer(),
                            rx.button(
                                rx.icon(tag="trash", size=18),
                                on_click=CalculatorState.clear_history,
                                background="rgba(255, 71, 87, 0.1)",
                                border="1px solid rgba(255, 71, 87, 0.3)",
                                border_radius="10px",
                                padding="8px",
                                cursor="pointer",
                                transition="all 0.2s",
                                _hover={
                                    "background": "rgba(255, 71, 87, 0.2)",
                                },
                            ),
                            width="100%",
                            align_items="center",
                            margin_bottom="16px",
                        ),
                        rx.divider(border_color="rgba(255, 255, 255, 0.05)"),
                        rx.cond(
                            CalculatorState.history.length() > 0,
                            rx.vstack(
                                rx.foreach(CalculatorState.history, history_item),
                                width="100%",
                                spacing="0",
                                overflow_y="auto",
                                max_height="calc(100vh - 140px)",
                                padding_right="8px",
                            ),
                            rx.box(
                                rx.vstack(
                                    rx.icon(tag="file", size=48, color="#404050"),
                                    rx.text(
                                        "Sin cálculos aún",
                                        font_size="16px",
                                        color="#606070",
                                        margin_top="16px",
                                    ),
                                    align_items="center",
                                ),
                                padding_y="60px",
                            ),
                        ),
                        spacing="4",
                        width="100%",
                        height="100%",
                    ),
                    width="320px",
                    min_height="100vh",
                    background="#17171f",
                    border_left="1px solid rgba(255, 255, 255, 0.05)",
                    padding="24px",
                    overflow_y="auto",
                ),
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background="linear-gradient(135deg, #0f0f15 0%, #1a1a24 100%)",
        min_height="100vh",
        width="100%",
    )


app = rx.App(
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap",
    ],
    theme=rx.theme(
        appearance="dark",
        accent_color="blue",
    ),
)
app.add_page(index, route="/", title="Calculadora Pro")
