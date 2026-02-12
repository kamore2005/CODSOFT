import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CODSOFT - To-Do List")
        self.root.geometry("500x500")
        self.root.config(bg="#1e1e2f")

        self.tasks = []

        # Title Label
        title = tk.Label(root, text="To-Do List Application",
                         font=("Arial", 18, "bold"),
                         bg="#1e1e2f", fg="white")
        title.pack(pady=10)

        # Entry Frame
        entry_frame = tk.Frame(root, bg="#1e1e2f")
        entry_frame.pack(pady=10)

        self.task_entry = tk.Entry(entry_frame, width=30, font=("Arial", 12))
        self.task_entry.grid(row=0, column=0, padx=5)

        add_button = tk.Button(entry_frame, text="Add Task",
                               command=self.add_task,
                               bg="#4CAF50", fg="white", width=10)
        add_button.grid(row=0, column=1)

        # Listbox Frame
        list_frame = tk.Frame(root)
        list_frame.pack(pady=10)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_listbox = tk.Listbox(list_frame,
                                       width=50,
                                       height=12,
                                       font=("Arial", 12),
                                       yscrollcommand=scrollbar.set,
                                       selectbackground="#6a5acd")
        self.task_listbox.pack()

        scrollbar.config(command=self.task_listbox.yview)

        # Button Frame
        button_frame = tk.Frame(root, bg="#1e1e2f")
        button_frame.pack(pady=15)

        complete_btn = tk.Button(button_frame, text="Mark Completed",
                                 command=self.mark_completed,
                                 bg="#2196F3", fg="white", width=15)
        complete_btn.grid(row=0, column=0, padx=5)

        delete_btn = tk.Button(button_frame, text="Delete Task",
                               command=self.delete_task,
                               bg="#f44336", fg="white", width=12)
        delete_btn.grid(row=0, column=1, padx=5)

        clear_btn = tk.Button(root, text="Clear All Tasks",
                              command=self.clear_tasks,
                              bg="#ff9800", fg="white", width=20)
        clear_btn.pack(pady=5)

    def add_task(self):
        task = self.task_entry.get().strip()
        if task == "":
            messagebox.showwarning("Warning", "Task cannot be empty!")
        else:
            self.tasks.append(task)
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)

    def delete_task(self):
        try:
            selected = self.task_listbox.curselection()[0]
            self.task_listbox.delete(selected)
            del self.tasks[selected]
        except:
            messagebox.showwarning("Warning", "Select a task to delete!")

    def mark_completed(self):
        try:
            selected = self.task_listbox.curselection()[0]
            task = self.task_listbox.get(selected)
            self.task_listbox.delete(selected)
            self.task_listbox.insert(selected, f"✔ {task}")
        except:
            messagebox.showwarning("Warning", "Select a task to mark complete!")

    def clear_tasks(self):
        confirm = messagebox.askyesno("Confirm", "Delete all tasks?")
        if confirm:
            self.task_listbox.delete(0, tk.END)
            self.tasks.clear()

# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
