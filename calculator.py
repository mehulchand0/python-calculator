
import tkinter as tk
import math
import ast
import operator


# ==========================================
# PART 1: CALCULATOR LOGIC
# ==========================================

class Calculator:

    def __init__(self, root):
        self.root = root
        self.root.title("Smart Calculator")
        self.root.geometry("420x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#172235")

        self.expression = tk.StringVar()
        self.advanced_mode = False

        self.create_gui()

    # ======================================
    # PART 2: CREATE GUI
    # ======================================

    def create_gui(self):

        # Heading
        title = tk.Label(
            self.root,
            text="SMART CALCULATOR",
            font=("Arial", 20, "bold"),
            bg="#172235",
            fg="white"
        )
        title.pack(pady=15)

        # Display screen
        self.display = tk.Entry(
            self.root,
            textvariable=self.expression,
            font=("Arial", 25),
            justify="right",
            bg="#26354A",
            fg="white",
            insertbackground="white",
            bd=0
        )
        self.display.pack(
            padx=20,
            pady=15,
            ipady=20,
            fill="x"
        )

        # Button container
        self.button_frame = tk.Frame(
            self.root,
            bg="#172235"
        )
        self.button_frame.pack(
            padx=15,
            pady=10,
            fill="both",
            expand=True
        )

        self.create_buttons()

        # Keyboard support
        self.root.bind("<Return>", lambda event: self.calculate())
        self.root.bind("<KP_Enter>", lambda event: self.calculate())
        self.root.bind("<Escape>", lambda event: self.clear())

    # ======================================
    # PART 3: BUTTON CREATION
    # ======================================

    def create_buttons(self):

        buttons = [
            ["AC", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["±", "0", ".", "="]
        ]

        for row_index, row in enumerate(buttons):

            for col_index, text in enumerate(row):

                button = tk.Button(
                    self.button_frame,
                    text=text,
                    font=("Arial", 18, "bold"),
                    bg=self.get_button_color(text),
                    fg="white",
                    activebackground="#506580",
                    activeforeground="white",
                    bd=0,
                    cursor="hand2",
                    command=lambda value=text: self.button_click(value)
                )

                button.grid(
                    row=row_index,
                    column=col_index,
                    padx=5,
                    pady=5,
                    sticky="nsew"
                )

        for i in range(5):
            self.button_frame.rowconfigure(i, weight=1)

        for i in range(4):
            self.button_frame.columnconfigure(i, weight=1)

        # Advanced functions button
        advanced_button = tk.Button(
            self.root,
            text="ADVANCED FUNCTIONS",
            font=("Arial", 13, "bold"),
            bg="#187BCE",
            fg="white",
            bd=0,
            command=self.toggle_advanced
        )
        advanced_button.pack(
            fill="x",
            padx=20,
            pady=10,
            ipady=10
        )

        self.advanced_frame = tk.Frame(
            self.root,
            bg="#172235"
        )
        self.advanced_frame.pack(
            fill="x",
            padx=15
        )

        self.create_advanced_buttons()

    # ======================================
    # PART 4: BUTTON COLORS
    # ======================================

    def get_button_color(self, text):

        if text == "=":
            return "#187BCE"

        elif text in ["AC", "⌫", "%", "÷", "×", "-", "+"]:
            return "#34465F"

        else:
            return "#26354A"

    # ======================================
    # PART 5: ADVANCED BUTTONS
    # ======================================

    def create_advanced_buttons(self):

        functions = [
            "sqrt(", "square(", "pow(", "mod(",
            "sin(", "cos(", "tan(", "log(",
            "ln(", "factorial(", "pi", "e",
            "(", ")", "^", "percent("
        ]

        for index, function in enumerate(functions):

            button = tk.Button(
                self.advanced_frame,
                text=function,
                font=("Arial", 11, "bold"),
                bg="#34465F",
                fg="white",
                bd=0,
                cursor="hand2",
                command=lambda value=function: self.insert_function(value)
            )

            button.grid(
                row=index // 4,
                column=index % 4,
                padx=3,
                pady=3,
                sticky="nsew",
                ipady=8
            )

        for i in range(4):
            self.advanced_frame.columnconfigure(i, weight=1)

    # ======================================
    # PART 6: BUTTON CLICK OPERATIONS
    # ======================================

    def button_click(self, value):

        if value == "AC":
            self.clear()

        elif value == "⌫":
            self.backspace()

        elif value == "=":
            self.calculate()

        elif value == "±":
            self.toggle_sign()

        else:
            symbols = {
                "×": "*",
                "÷": "/"
            }

            self.expression.set(
                self.expression.get() + symbols.get(value, value)
            )

    def insert_function(self, value):

        self.expression.set(
            self.expression.get() + value
        )

    # ======================================
    # PART 7: BASIC FUNCTIONS
    # ======================================

    def clear(self):
        self.expression.set("")

    def backspace(self):

        current = self.expression.get()

        self.expression.set(current[:-1])

    def toggle_sign(self):

        current = self.expression.get()

        if current:
            if current.startswith("-"):
                self.expression.set(current[1:])
            else:
                self.expression.set("-" + current)

    # ======================================
    # PART 8: SAFE MATHEMATICAL CALCULATOR
    # ======================================

    def safe_calculate(self, expression):

        # Allowed mathematical operators
        operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod,
            ast.USub: operator.neg,
            ast.UAdd: operator.pos
        }

        # Allowed mathematical functions
        functions = {
            "sqrt": math.sqrt,
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "log": math.log10,
            "ln": math.log,
            "factorial": math.factorial,
            "square": lambda x: x ** 2,
            "pow": pow,
            "mod": operator.mod,
            "percent": lambda x: x / 100
        }

        constants = {
            "pi": math.pi,
            "e": math.e
        }

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            elif isinstance(node, ast.Constant):

                if type(node.value) not in (int, float):
                    raise ValueError("Invalid number")

                return node.value

            elif isinstance(node, ast.BinOp):

                operation = operators.get(type(node.op))

                if operation is None:
                    raise ValueError("Invalid operator")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 1000:
                    raise ValueError("Power too large")

                result = operation(left, right)

                if isinstance(result, complex):
                    raise ValueError("Complex numbers not supported")

                return result

            elif isinstance(node, ast.UnaryOp):

                operation = operators.get(type(node.op))

                if operation is None:
                    raise ValueError("Invalid operation")

                return operation(evaluate(node.operand))

            elif isinstance(node, ast.Call):

                if not isinstance(node.func, ast.Name):
                    raise ValueError("Invalid function")

                name = node.func.id

                if name not in functions or node.keywords:
                    raise ValueError("Function not allowed")

                arguments = [
                    evaluate(argument)
                    for argument in node.args
                ]

                if name in ["pow", "mod"]:
                    if len(arguments) != 2:
                        raise ValueError("Two arguments required")
                elif len(arguments) != 1:
                    raise ValueError("One argument required")

                if name == "factorial":
                    number = arguments[0]

                    if not isinstance(number, int) or number < 0:
                        raise ValueError("Factorial needs a non-negative integer")

                return functions[name](*arguments)

            elif isinstance(node, ast.Name):

                if node.id in constants:
                    return constants[node.id]

                raise ValueError("Unknown constant")

            else:
                raise ValueError("Invalid expression")

        try:

            tree = ast.parse(expression, mode="eval")

            result = evaluate(tree)

            if isinstance(result, float) and not math.isfinite(result):
                raise ValueError("Result is not finite")

            return result

        except (SyntaxError, OverflowError, RecursionError):
            raise ValueError("Invalid calculation")

    # ======================================
    # PART 9: CALCULATE RESULT
    # ======================================

    def calculate(self):

        expression = self.expression.get()

        if not expression:
            return

        try:

            result = self.safe_calculate(expression)

            if isinstance(result, float):
                result = round(result, 10)

            self.expression.set(str(result))

        except ZeroDivisionError:
            self.expression.set("Cannot divide by zero")

        except ValueError as error:
            self.expression.set(str(error))

        except (TypeError, ArithmeticError):
            self.expression.set("Calculation error")

    # ======================================
    # PART 10: ADVANCED MODE
    # ======================================

    def toggle_advanced(self):

        self.advanced_mode = not self.advanced_mode

        if self.advanced_mode:
            self.root.geometry("420x760")
            self.advanced_frame.pack(
                fill="x",
                padx=15
            )

        else:
            self.root.geometry("420x650")
            self.advanced_frame.pack_forget()


# ==========================================
# PART 11: START THE APPLICATION
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    calculator = Calculator(root)

    root.mainloop()
