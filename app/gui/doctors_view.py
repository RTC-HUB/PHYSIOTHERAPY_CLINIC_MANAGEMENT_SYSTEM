import tkinter as tk
from tkinter import ttk, messagebox
from app.models.doctor import Doctor
from app.gui import validators
from app.gui.base_window import BaseWindow

def open_doctors_window(parent):
    win = BaseWindow(parent, title="Doctor Management")
    container = win.get_content_frame()

    # --- Table (Treeview) Section ---
    columns = ("doctor_id", "full_name", "specialization", "phone_number", "email", "available_days", "available_hours")
    tree = ttk.Treeview(container, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=130, anchor="center")
    tree.grid(row=0, column=0, columnspan=3, pady=10, sticky="nsew")

    # Add Scrollbar
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=0, column=3, sticky="ns")

    # --- Form Section ---
    form_frame = ttk.Frame(container, padding=10)
    form_frame.grid(row=1, column=0, columnspan=4, pady=10, sticky="ew")

    entries = {}
    for i, field in enumerate(columns):
        label = ttk.Label(form_frame, text=field.replace("_", " ").title())
        label.grid(row=i, column=0, padx=5, pady=4, sticky="w")

        entry = ttk.Entry(form_frame, width=30)
        entry.grid(row=i, column=1, padx=5, pady=4, sticky="w")
        entries[field] = entry

    # --- CRUD Functions ---
    def refresh_tree():
        for r in tree.get_children():
            tree.delete(r)
        doctors = Doctor.get_all()
        for d in doctors:
            tree.insert("", "end", values=(
                d.doctor_id,
                d.full_name,
                d.specialization,
                d.phone_number,
                d.email,
                d.available_days,
                d.available_hours
            ))

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            for i, f in enumerate(columns):
                entries[f].delete(0, tk.END)
                entries[f].insert(0, values[i])

    def add_doctor():
        data = {f: entries[f].get() for f in columns}
        if not validators.validate_email(data["email"]) or not validators.validate_phone(data["phone_number"]):
            return
        Doctor.create_doctor(data)
        refresh_tree()
        messagebox.showinfo("Success", "Doctor added successfully.")

    def update_doctor():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a doctor to update.")
            return
        did = tree.item(selected[0])["values"][0]
        data = {f: entries[f].get() for f in columns if f != "doctor_id"}
        if not validators.validate_email(data["email"]) or not validators.validate_phone(data["phone_number"]):
            messagebox.showerror("Validation Error", "Invalid email or phone number.")
            return
        Doctor.update_doctor(did, data)
        refresh_tree()
        messagebox.showinfo("Success", "Doctor updated successfully.")

    def delete_doctor():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a doctor to delete.")
            return
        did = tree.item(selected[0])["values"][0]
        Doctor.delete_doctor(did)
        refresh_tree()
        messagebox.showinfo("Success", "Doctor deleted successfully.")

    tree.bind("<ButtonRelease-1>", select_row)

    # --- Buttons Section ---
    button_frame = ttk.Frame(container, padding=10)
    button_frame.grid(row=2, column=0, columnspan=4, pady=15)

    ttk.Button(button_frame, text="Add Doctor", command=add_doctor).grid(row=0, column=0, padx=10)
    ttk.Button(button_frame, text="Update Doctor", command=update_doctor).grid(row=0, column=1, padx=10)
    ttk.Button(button_frame, text="Delete Doctor", command=delete_doctor).grid(row=0, column=2, padx=10)

    # --- Final setup ---
    refresh_tree()
    # No separate mainloop here; the single root mainloop runs the app.
