import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("CODSOFT - Calculator")
        self.root.geometry("400x550")
        self.root.resizable(False, False)
        self.root.config(bg="#1e1e2f")

        self.expression = ""

        # Display Entry
        self.display = tk.Entry(root, font=("Arial", 24),
                                borderwidth=5, relief=tk.RIDGE,
                                justify="right")
        self.display.pack(padx=10, pady=20, fill="both")

        # Button Frame
        button_frame = tk.Frame(root, bg="#1e1e2f")
        button_frame.pack()

        # Button Layout
        buttons = [
            ('7', '8', '9', '/'),
            ('4', '5', '6', '*'),
            ('1', '2', '3', '-'),
            ('0', '.', '=', '+')
        ]

        for row in buttons:
            row_frame = tk.Frame(button_frame, bg="#1e1e2f")
            row_frame.pack(expand=True, fill="both")

            for btn_text in row:
                button = tk.Button(
                    row_frame,
                    text=btn_text,
                    font=("Arial", 18),
                    bg="#3a3a5f",
                    fg="white",
                    width=5,
                    height=2,
                    command=lambda x=btn_text: self.on_button_click(x)
                )
                button.pack(side="left", expand=True, fill="both", padx=5, pady=5)

        # Clear & Delete Buttons
        control_frame = tk.Frame(root, bg="#1e1e2f")
        control_frame.pack(pady=10)

        clear_btn = tk.Button(control_frame, text="Clear",
                              font=("Arial", 14),
                              bg="#f44336", fg="white",
                              width=10,
                              command=self.clear_display)
        clear_btn.grid(row=0, column=0, padx=10)

        delete_btn = tk.Button(control_frame, text="Delete",
                               font=("Arial", 14),
                               bg="#ff9800", fg="white",
                               width=10,
                               command=self.delete_last)
        delete_btn.grid(row=0, column=1, padx=10)

    def on_button_click(self, value):
        if value == "=":
            self.calculate_result()
        else:
            self.expression += str(value)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, self.expression)

    def calculate_result(self):
        try:
            result = eval(self.expression)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, result)
            self.expression = str(result)
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero!")
            self.clear_display()
        except:
            messagebox.showerror("Error", "Invalid Input!")
            self.clear_display()

    def clear_display(self):
        self.expression = ""
        self.display.delete(0, tk.END)

    def delete_last(self):
        self.expression = self.expression[:-1]
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
