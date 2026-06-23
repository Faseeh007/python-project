import tkinter as tk

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python GUI Calculator")
        self.root.geometry("320x420")
        self.root.resizable(False, False) # Keep the window a fixed size

        # Variable to store the current mathematical expression
        self.expression = ""
        # Variable linked to the display screen
        self.display_var = tk.StringVar()

        self.setup_ui()

    def setup_ui(self):
        # 1. The Display Screen
        display = tk.Entry(
            self.root, 
            textvariable=self.display_var, 
            font=('Helvetica', 24, 'bold'), 
            bg="#f0f0f0", 
            bd=10, 
            justify="right"
        )
        # Span across all 4 columns
        display.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20, pady=10)

        # 2. Button Layout Strategy
        # A list of tuples containing (Button Text, Row, Column)
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]

        # 3. Create and Place Buttons
        for (text, row, col) in buttons:
            if text == '=':
                btn = tk.Button(self.root, text=text, font=('Helvetica', 18, 'bold'), bg="#4caf50", fg="white", 
                                command=self.evaluate)
            elif text == 'C':
                btn = tk.Button(self.root, text=text, font=('Helvetica', 18, 'bold'), bg="#f44336", fg="white", 
                                command=self.clear)
            else:
                # Use a lambda function to pass the specific button's text to the click method
                btn = tk.Button(self.root, text=text, font=('Helvetica', 18), 
                                command=lambda t=text: self.click(t))
            
            # Make the buttons fill their grid cells
            btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

        # 4. Configure grid weights so buttons size evenly
        for i in range(5):
            self.root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)

    # --- Application Logic ---

    def click(self, char):
        """Adds the clicked button's character to the expression."""
        self.expression += str(char)
        self.display_var.set(self.expression)

    def clear(self):
        """Wipes the display screen clean."""
        self.expression = ""
        self.display_var.set("")

    def evaluate(self):
        """Calculates the final result."""
        try:
            # Python's built-in eval() magically does the math in the string
            result = str(eval(self.expression))
            self.display_var.set(result)
            
            # Set the expression to the result so the user can keep calculating (e.g., 5 + 5 = 10 -> * 2 = 20)
            self.expression = result 
            
        except ZeroDivisionError:
            self.display_var.set("Error: Div by 0")
            self.expression = ""
        except Exception:
            self.display_var.set("Error")
            self.expression = ""


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()