import tkinter as tk
from tkinter import messagebox
import random

class RockPaperScissors:
    def __init__(self, root):
        self.root = root
        self.root.title("CODSOFT - Rock Paper Scissors")
        self.root.geometry("600x550")
        self.root.resizable(False, False)
        self.root.config(bg="#1e1e2f")

        self.user_score = 0
        self.computer_score = 0

        # Emoji Mapping
        self.emoji = {
            "Rock": "✊",
            "Paper": "✋",
            "Scissors": "✌"
        }

        # Title
        title = tk.Label(root,
                         text="Rock Paper Scissors",
                         font=("Arial", 22, "bold"),
                         bg="#1e1e2f",
                         fg="white")
        title.pack(pady=15)

        # Display Frame
        display_frame = tk.Frame(root, bg="#1e1e2f")
        display_frame.pack(pady=20)

        self.user_label = tk.Label(display_frame,
                                   text="You",
                                   font=("Arial", 14, "bold"),
                                   bg="#1e1e2f",
                                   fg="white")
        self.user_label.grid(row=0, column=0, padx=80)

        self.computer_label = tk.Label(display_frame,
                                       text="Computer",
                                       font=("Arial", 14, "bold"),
                                       bg="#1e1e2f",
                                       fg="white")
        self.computer_label.grid(row=0, column=1, padx=80)

        self.user_choice_display = tk.Label(display_frame,
                                            text="❔",
                                            font=("Arial", 80),
                                            bg="#1e1e2f")
        self.user_choice_display.grid(row=1, column=0, padx=80)

        self.computer_choice_display = tk.Label(display_frame,
                                                text="❔",
                                                font=("Arial", 80),
                                                bg="#1e1e2f")
        self.computer_choice_display.grid(row=1, column=1, padx=80)

        # Result Label
        self.result_label = tk.Label(root,
                                     text="Choose Rock, Paper or Scissors",
                                     font=("Arial", 14),
                                     bg="#1e1e2f",
                                     fg="white")
        self.result_label.pack(pady=10)

        # Buttons
        button_frame = tk.Frame(root, bg="#1e1e2f")
        button_frame.pack(pady=20)

        for choice in ["Rock", "Paper", "Scissors"]:
            btn = tk.Button(button_frame,
                            text=f"{self.emoji[choice]}  {choice}",
                            font=("Arial", 14),
                            bg="#3a3a5f",
                            fg="white",
                            width=15,
                            command=lambda c=choice: self.play(c))
            btn.pack(side="left", padx=15)

        # Score Display
        self.score_label = tk.Label(root,
                                    text="User: 0   |   Computer: 0",
                                    font=("Arial", 16, "bold"),
                                    bg="#1e1e2f",
                                    fg="#00ffcc")
        self.score_label.pack(pady=15)

        # Reset Button
        reset_btn = tk.Button(root,
                              text="Reset Game",
                              font=("Arial", 12),
                              bg="#f44336",
                              fg="white",
                              width=15,
                              command=self.reset_game)
        reset_btn.pack(pady=10)

    def play(self, user_choice):
        computer_choice = random.choice(["Rock", "Paper", "Scissors"])

        # Show Emoji
        self.user_choice_display.config(text=self.emoji[user_choice])
        self.computer_choice_display.config(text=self.emoji[computer_choice])

        # Game Logic
        if user_choice == computer_choice:
            result = "It's a Tie!"
            color = "yellow"
        elif (user_choice == "Rock" and computer_choice == "Scissors") or \
             (user_choice == "Paper" and computer_choice == "Rock") or \
             (user_choice == "Scissors" and computer_choice == "Paper"):
            result = "You Win!"
            self.user_score += 1
            color = "green"
        else:
            result = "Computer Wins!"
            self.computer_score += 1
            color = "red"

        self.result_label.config(text=result, fg=color)

        self.score_label.config(
            text=f"User: {self.user_score}   |   Computer: {self.computer_score}"
        )

    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.user_choice_display.config(text="❔")
        self.computer_choice_display.config(text="❔")
        self.result_label.config(text="Choose Rock, Paper or Scissors", fg="white")
        self.score_label.config(text="User: 0   |   Computer: 0")
        messagebox.showinfo("Reset", "Game has been reset!")

if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissors(root)
    root.mainloop()
