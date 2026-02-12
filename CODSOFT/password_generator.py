import tkinter as tk
from tkinter import messagebox
import random
import string

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("CODSOFT - Password Generator")
        self.root.geometry("450x500")
        self.root.resizable(False, False)
        self.root.config(bg="#1e1e2f")

        # Title
        title = tk.Label(root, text="Password Generator",
                         font=("Arial", 18, "bold"),
                         bg="#1e1e2f", fg="white")
        title.pack(pady=15)

        # Length Input
        length_frame = tk.Frame(root, bg="#1e1e2f")
        length_frame.pack(pady=5)

        tk.Label(length_frame, text="Password Length:",
                 font=("Arial", 12),
                 bg="#1e1e2f", fg="white").pack(side="left")

        self.length_entry = tk.Entry(length_frame, width=5, font=("Arial", 12))
        self.length_entry.pack(side="left", padx=10)

        # Options
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.number_var = tk.BooleanVar(value=True)
        self.symbol_var = tk.BooleanVar(value=True)

        options_frame = tk.Frame(root, bg="#1e1e2f")
        options_frame.pack(pady=10)

        tk.Checkbutton(options_frame, text="Uppercase Letters",
                       variable=self.upper_var,
                       bg="#1e1e2f", fg="white",
                       selectcolor="#1e1e2f").pack(anchor="w")

        tk.Checkbutton(options_frame, text="Lowercase Letters",
                       variable=self.lower_var,
                       bg="#1e1e2f", fg="white",
                       selectcolor="#1e1e2f").pack(anchor="w")

        tk.Checkbutton(options_frame, text="Numbers",
                       variable=self.number_var,
                       bg="#1e1e2f", fg="white",
                       selectcolor="#1e1e2f").pack(anchor="w")

        tk.Checkbutton(options_frame, text="Symbols",
                       variable=self.symbol_var,
                       bg="#1e1e2f", fg="white",
                       selectcolor="#1e1e2f").pack(anchor="w")

        # Generate Button
        generate_btn = tk.Button(root, text="Generate Password",
                                 font=("Arial", 14),
                                 bg="#4CAF50", fg="white",
                                 command=self.generate_password)
        generate_btn.pack(pady=15)

        # Output Field
        self.password_display = tk.Entry(root,
                                         font=("Arial", 14),
                                         width=30,
                                         justify="center")
        self.password_display.pack(pady=10)

        # Strength Label
        self.strength_label = tk.Label(root,
                                       text="Strength: ",
                                       font=("Arial", 12, "bold"),
                                       bg="#1e1e2f", fg="white")
        self.strength_label.pack(pady=5)

        # Copy Button
        copy_btn = tk.Button(root, text="Copy to Clipboard",
                             font=("Arial", 12),
                             bg="#2196F3", fg="white",
                             command=self.copy_password)
        copy_btn.pack(pady=10)

    def generate_password(self):
        try:
            length = int(self.length_entry.get())
            if length <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Enter a valid positive number!")
            return

        characters = ""

        if self.upper_var.get():
            characters += string.ascii_uppercase
        if self.lower_var.get():
            characters += string.ascii_lowercase
        if self.number_var.get():
            characters += string.digits
        if self.symbol_var.get():
            characters += string.punctuation

        if characters == "":
            messagebox.showwarning("Warning", "Select at least one character type!")
            return

        password = ''.join(random.choice(characters) for _ in range(length))

        self.password_display.delete(0, tk.END)
        self.password_display.insert(0, password)

        self.update_strength(length)

    def update_strength(self, length):
        if length < 6:
            strength = "Weak"
            color = "red"
        elif 6 <= length <= 10:
            strength = "Medium"
            color = "orange"
        else:
            strength = "Strong"
            color = "green"

        self.strength_label.config(text=f"Strength: {strength}", fg=color)

    def copy_password(self):
        password = self.password_display.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Copied", "Password copied to clipboard!")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()
