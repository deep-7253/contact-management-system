
import tkinter as tk
from tkinter import ttk, messagebox
from contact_manager import ContactManager
from algorithms import linear_search, merge_sort


class ContactApp:
    def __init__(self, root):
        self.root = root
        self.manager = ContactManager()

        root.title("Contact Management System")
        root.geometry("1000x650")
        root.minsize(800, 550)
        root.configure(bg="#eef2f7")

        # Header
        header = tk.Frame(root, bg="#162a46")
        header.pack(fill="x", padx=15, pady=15)

        tk.Label(
            header,
            text="CONTACT MANAGEMENT SYSTEM",
            font=("Arial", 22, "bold"),
            bg="#162a46",
            fg="white"
        ).pack(pady=(18, 5))

        tk.Label(
            header,
            text="COM5013 - Algorithms and Data Structures",
            font=("Arial", 12),
            bg="#162a46",
            fg="#cbd5e1"
        ).pack(pady=(0, 18))

        # Contact details section
        details = tk.Frame(root, bg="white", padx=15, pady=15)
        details.pack(fill="x", padx=15)

        tk.Label(
            details,
            text="Contact Details",
            font=("Arial", 14, "bold"),
            bg="white"
        ).grid(row=0, column=0, columnspan=2, sticky="w")

        details.columnconfigure(0, weight=1)
        details.columnconfigure(1, weight=1)

        self.name_entry = self.create_field(
            details, "Full Name", 1, 0
        )

        self.phone_entry = self.create_field(
            details, "Phone Number", 1, 1
        )

        self.email_entry = self.create_field(
            details, "Email Address", 3, 0
        )

        self.address_entry = self.create_field(
            details, "Postal Address", 3, 1
        )

        # Contact buttons
        buttons = tk.Frame(root, bg="#eef2f7")
        buttons.pack(fill="x", padx=15, pady=15)

        button_names = [
            ("Add Contact", "#15803d", self.add_contact),
            ("Update Contact", "#2563eb", self.update_contact),
            ("Delete Contact", "#dc2626", self.delete_contact),
            ("Clear Fields", "#64748b", self.clear_fields)
        ]

        for text, colour, command in button_names:
            self.create_button(
                buttons, text, colour, command
            ).pack(
                side="left", expand=True, fill="x", padx=3
            )

        # Search and sort section
        tk.Label(
            root,
            text="Search and Sort",
            font=("Arial", 14, "bold"),
            bg="#eef2f7"
        ).pack(anchor="w", padx=15)

        search_frame = tk.Frame(root, bg="#eef2f7")
        search_frame.pack(fill="x", padx=15, pady=10)

        self.search_entry = tk.Entry(
            search_frame, font=("Arial", 12)
        )

        self.search_entry.pack(
            side="left", fill="x", expand=True,
            ipady=8, padx=(0, 5)
        )

        self.create_button(
            search_frame, "Search", "#2563eb", self.search_contacts
        ).pack(side="left", padx=3)

        self.create_button(
            search_frame, "Sort A-Z", "#7c3aed", self.sort_contacts
        ).pack(side="left", padx=3)

        self.create_button(
            search_frame, "Show All", "#475569", self.show_all
        ).pack(side="left", padx=3)

        # Contact table
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            font=("Arial", 11),
            rowheight=32,
            background="white",
            fieldbackground="white"
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 11, "bold"),
            background="#dfe5ee",
            foreground="#162a46"
        )

        columns = ("name", "phone", "email", "address")

        self.table = ttk.Treeview(
            root, columns=columns, show="headings"
        )

        self.table.heading("name", text="Full Name")
        self.table.heading("phone", text="Phone Number")
        self.table.heading("email", text="Email Address")
        self.table.heading("address", text="Postal Address")

        for column in columns:
            self.table.column(column, width=190, anchor="w")

        self.table.tag_configure("even", background="white")
        self.table.tag_configure("odd", background="#e7ecf4")

        self.table.pack(
            fill="both", expand=True,
            padx=15, pady=(5, 15)
        )
        self.table.bind("<<TreeviewSelect>>", self.select_contact)
        try:
            self.manager.load_contacts()
            self.show_all()
        except (OSError, ValueError) as error:
            messagebox.showerror("Load Error", str(error))
            root.destroy()

    def create_field(self, parent, text, row, column):
        tk.Label(
            parent,
            text=text,
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#162a46"
        ).grid(
            row=row, column=column,
            sticky="w", padx=5, pady=(10, 5)
        )

        entry = tk.Entry(
            parent,
            font=("Arial", 12),
            relief="solid",
            bd=1
        )

        entry.grid(
            row=row + 1, column=column,
            sticky="ew", padx=5, ipady=7
        )

        return entry


    def create_button(self, parent, text, colour, command=None):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=colour,
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=10
        )

    def add_contact(self):
        try:
            self.manager.add_contact(
                self.name_entry.get(),
                self.phone_entry.get(),
                self.email_entry.get(),
                self.address_entry.get()
            )
            self.save_data()
            self.show_all()
            self.clear_fields()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def show_all(self):
        self.display_contacts(self.manager.get_all_contacts())

    def display_contacts(self, contacts):
        for row in self.table.get_children():
            self.table.delete(row)

        for i, contact in enumerate(contacts):
            tag = "even" if i % 2 == 0 else "odd"

            self.table.insert(
                "", "end",
                iid=contact.phone,
                values=(
                    contact.name,
                    contact.phone,
                    contact.email,
                    contact.address
                ),
                tags=(tag,)
            )

    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)
    def select_contact(self, event):
        selected = self.table.selection()

        if not selected:
            return

        contact = self.manager.find_contact(selected[0])

        if contact is None:
            return

        self.clear_fields()

        self.name_entry.insert(0, contact.name)
        self.phone_entry.insert(0, contact.phone)
        self.email_entry.insert(0, contact.email)
        self.address_entry.insert(0, contact.address)

    def update_contact(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a contact first")
            return

        try:
            self.manager.update_contact(
                selected[0],
                self.name_entry.get(),
                self.phone_entry.get(),
                self.email_entry.get(),
                self.address_entry.get()
            )
            self.save_data()

            self.show_all()
            self.clear_fields()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def delete_contact(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a contact first")
            return

        confirm = messagebox.askyesno(
            "Delete Contact",
            "Are you sure you want to delete this contact?"
        )

        if confirm:
            try:
                self.manager.delete_contact(selected[0])
                self.save_data()
                self.show_all()
                self.clear_fields()

            except ValueError as error:
                messagebox.showerror("Error", str(error))
    def search_contacts(self):
        query = self.search_entry.get()

        contacts = self.manager.get_all_contacts()

        results = linear_search(contacts, query)

        self.display_contacts(results)

    def sort_contacts(self):
        contacts = self.manager.get_all_contacts()

        sorted_contacts = merge_sort(contacts)

        self.display_contacts(sorted_contacts)
    def save_data(self):
        try:
            self.manager.save_contacts()
        except OSError as error:
            messagebox.showerror("Save Error", str(error))
def main():
    root = tk.Tk()
    app = ContactApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
