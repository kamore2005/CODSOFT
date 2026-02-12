import tkinter as tk
from tkinter import messagebox

class ContactBook:
    def __init__(self, root):
        self.root = root
        self.root.title("CODSOFT - Contact Book")
        self.root.geometry("650x600")
        self.root.config(bg="#1e1e2f")

        self.contacts = []

        # Title
        title = tk.Label(root,
                         text="Contact Book",
                         font=("Arial", 22, "bold"),
                         bg="#1e1e2f",
                         fg="white")
        title.pack(pady=15)

        # Input Frame
        input_frame = tk.Frame(root, bg="#1e1e2f")
        input_frame.pack(pady=10)

        self.name_entry = self.create_input(input_frame, "Name", 0)
        self.phone_entry = self.create_input(input_frame, "Phone", 1)
        self.email_entry = self.create_input(input_frame, "Email", 2)
        self.address_entry = self.create_input(input_frame, "Address", 3)

        # Buttons Frame
        button_frame = tk.Frame(root, bg="#1e1e2f")
        button_frame.pack(pady=15)

        self.create_button(button_frame, "Add Contact", self.add_contact, "#4CAF50", 0)
        self.create_button(button_frame, "Update Contact", self.update_contact, "#2196F3", 1)
        self.create_button(button_frame, "Delete Contact", self.delete_contact, "#f44336", 2)
        self.create_button(button_frame, "Search Contact", self.search_contact, "#ff9800", 3)

        # Contact List
        list_frame = tk.Frame(root)
        list_frame.pack(pady=10)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.contact_listbox = tk.Listbox(list_frame,
                                          width=80,
                                          height=12,
                                          font=("Arial", 11),
                                          yscrollcommand=scrollbar.set,
                                          selectbackground="#6a5acd")
        self.contact_listbox.pack()

        scrollbar.config(command=self.contact_listbox.yview)

        self.contact_listbox.bind("<<ListboxSelect>>", self.load_selected_contact)

    def create_input(self, frame, label_text, row):
        label = tk.Label(frame, text=label_text,
                         font=("Arial", 12),
                         bg="#1e1e2f", fg="white")
        label.grid(row=row, column=0, padx=10, pady=5, sticky="w")

        entry = tk.Entry(frame, width=40, font=("Arial", 12))
        entry.grid(row=row, column=1, padx=10, pady=5)
        return entry

    def create_button(self, frame, text, command, color, column):
        button = tk.Button(frame,
                           text=text,
                           font=("Arial", 12),
                           bg=color,
                           fg="white",
                           width=15,
                           command=command)
        button.grid(row=0, column=column, padx=8)

    def add_contact(self):
        name = self.name_entry.get()
        phone = self.phone_entry.get()
        email = self.email_entry.get()
        address = self.address_entry.get()

        if not name or not phone:
            messagebox.showwarning("Warning", "Name and Phone are required!")
            return

        contact = {"name": name, "phone": phone, "email": email, "address": address}
        self.contacts.append(contact)
        self.refresh_list()
        self.clear_fields()
        messagebox.showinfo("Success", "Contact added successfully!")

    def refresh_list(self):
        self.contact_listbox.delete(0, tk.END)
        for contact in self.contacts:
            display = f"{contact['name']} | {contact['phone']} | {contact['email']} | {contact['address']}"
            self.contact_listbox.insert(tk.END, display)

    def load_selected_contact(self, event):
        try:
            index = self.contact_listbox.curselection()[0]
            contact = self.contacts[index]

            self.name_entry.delete(0, tk.END)
            self.phone_entry.delete(0, tk.END)
            self.email_entry.delete(0, tk.END)
            self.address_entry.delete(0, tk.END)

            self.name_entry.insert(0, contact["name"])
            self.phone_entry.insert(0, contact["phone"])
            self.email_entry.insert(0, contact["email"])
            self.address_entry.insert(0, contact["address"])
        except:
            pass

    def update_contact(self):
        try:
            index = self.contact_listbox.curselection()[0]
            self.contacts[index] = {
                "name": self.name_entry.get(),
                "phone": self.phone_entry.get(),
                "email": self.email_entry.get(),
                "address": self.address_entry.get()
            }
            self.refresh_list()
            messagebox.showinfo("Success", "Contact updated successfully!")
        except:
            messagebox.showwarning("Warning", "Select a contact to update!")

    def delete_contact(self):
        try:
            index = self.contact_listbox.curselection()[0]
            del self.contacts[index]
            self.refresh_list()
            self.clear_fields()
            messagebox.showinfo("Deleted", "Contact deleted successfully!")
        except:
            messagebox.showwarning("Warning", "Select a contact to delete!")

    def search_contact(self):
        keyword = self.name_entry.get().lower()
        self.contact_listbox.delete(0, tk.END)

        for contact in self.contacts:
            if keyword in contact["name"].lower() or keyword in contact["phone"]:
                display = f"{contact['name']} | {contact['phone']} | {contact['email']} | {contact['address']}"
                self.contact_listbox.insert(tk.END, display)

    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBook(root)
    root.mainloop()
