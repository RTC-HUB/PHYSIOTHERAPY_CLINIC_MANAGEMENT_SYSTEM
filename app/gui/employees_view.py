import tkinter as tk
from tkinter import ttk, messagebox
from app.models.employee import Employee
from app.gui import validators
from app.gui.base_window import BaseWindow
import bcrypt

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def open_employees_window(parent):
    win = BaseWindow(parent, title="Employee Management")
    container = win.get_content_frame()

    # --- Treeview Section ---
    columns = ("employee_id", "full_name", "role", "phone_number", "email", "salary", "join_date", "shift")
    tree = ttk.Treeview(container, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=120, anchor="center")
    tree.grid(row=0, column=0, columnspan=3, pady=10, sticky="nsew")

    scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=0, column=3, sticky="ns")

    # --- Form Section ---
    form_frame = ttk.Frame(container, padding=10)
    form_frame.grid(row=1, column=0, columnspan=4, pady=10, sticky="ew")

    entries = {}
    roles = ["Admin", "Receptionist", "Therapist"]
    shifts = ["Morning", "Afternoon", "Evening"]

    for i, field in enumerate(columns):
        label = ttk.Label(form_frame, text=field.replace("_", " ").title())
        label.grid(row=i, column=0, padx=5, pady=4, sticky="w")

        if field == "role":
            entry = ttk.Combobox(form_frame, values=roles, state="readonly")
        elif field == "shift":
            entry = ttk.Combobox(form_frame, values=shifts, state="readonly")
        else:
            entry = ttk.Entry(form_frame, width=30)
        entry.grid(row=i, column=1, padx=5, pady=4, sticky="w")
        entries[field] = entry

    # Password field (not part of tree)
    ttk.Label(form_frame, text="Password").grid(row=len(columns), column=0, padx=5, pady=4, sticky="w")
    password_entry = ttk.Entry(form_frame, show="*", width=30)
    password_entry.grid(row=len(columns), column=1, padx=5, pady=4, sticky="w")

    # --- CRUD Functions ---
    def refresh_tree():
        for r in tree.get_children():
            tree.delete(r)
        employees = Employee.get_all()
        for emp in employees:
            tree.insert("", "end", values=(
                emp.employee_id,
                emp.full_name,
                emp.role,
                emp.phone_number,
                emp.email,
                emp.salary,
                emp.join_date,
                emp.shift
            ))

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            for i, f in enumerate(columns):
                entries[f].delete(0, tk.END)
                entries[f].insert(0, values[i])
            password_entry.delete(0, tk.END)  # Never populate password field

    def add_employee():
        data = {f: entries[f].get() for f in columns}
        data["password"] = password_entry.get()
        if not validators.validate_email(data["email"]) or not validators.validate_phone(data["phone_number"]):
            return
        if not validators.validate_numeric(data["salary"], "Salary"):
            return
        if not data["password"]:
            messagebox.showerror("Error", "Password cannot be empty.")
            return
        data["password_hash"] = hash_password(data["password"])
        Employee.create_employee(data)
        refresh_tree()
        messagebox.showinfo("Success", "Employee added successfully.")
        password_entry.delete(0, tk.END)

    def update_employee():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select an employee to update.")
            return
        eid = tree.item(selected[0])["values"][0]
        data = {f: entries[f].get() for f in columns if f != "employee_id"}
        data["password"] = password_entry.get()

        if not validators.validate_email(data["email"]) or not validators.validate_phone(data["phone_number"]):
            return
        if not validators.validate_numeric(data["salary"], "Salary"):
            return

        if data["password"]:
            data["password_hash"] = hash_password(data["password"])
        else:
            data.pop("password", None)

        Employee.update_employee(eid, data)
        refresh_tree()
        messagebox.showinfo("Success", "Employee updated successfully.")
        password_entry.delete(0, tk.END)

    def delete_employee():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select an employee to delete.")
            return
        eid = tree.item(selected[0])["values"][0]
        Employee.delete_employee(eid)
        refresh_tree()
        messagebox.showinfo("Success", "Employee deleted successfully.")

    tree.bind("<ButtonRelease-1>", select_row)

    # --- Buttons Section ---
    button_frame = ttk.Frame(container, padding=10)
    button_frame.grid(row=2, column=0, columnspan=4, pady=15)

    ttk.Button(button_frame, text="Add Employee", command=add_employee).grid(row=0, column=0, padx=10)
    ttk.Button(button_frame, text="Update Employee", command=update_employee).grid(row=0, column=1, padx=10)
    ttk.Button(button_frame, text="Delete Employee", command=delete_employee).grid(row=0, column=2, padx=10)

    refresh_tree()
    # No separate mainloop here; the single root mainloop runs the app.
