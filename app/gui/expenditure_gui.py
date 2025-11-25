import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from app.models.expenditure import Expenditure
from app.gui.base_window import BaseWindow
from app.gui import validators

def open_expenditure_window(parent):
    # Create themed window
    win = BaseWindow(parent, title="Expenditure Management")
    main_frame = win.get_content_frame()
    win.add_section("Manage Clinic Expenditures")

    # --- Columns for Treeview ---
    columns = ("expense_id", "description", "amount", "date", "category", "paid_to")

    # --- Treeview setup ---
    tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=12)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, anchor="center", width=150)
    tree.grid(row=1, column=0, columnspan=3, sticky="nsew", pady=(0, 20))

    # Scrollbar
    y_scroll = ttk.Scrollbar(main_frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=y_scroll.set)
    y_scroll.grid(row=1, column=3, sticky="ns")

    # --- Form frame ---
    form_frame = ttk.Frame(main_frame, padding=20)
    form_frame.grid(row=2, column=0, columnspan=4, sticky="ew", pady=10)

    entries = {}
    labels = [
        ("Expense ID", "expense_id"),
        ("Description", "description"),
        ("Amount", "amount"),
        ("Date", "date"),
        ("Category", "category"),
        ("Paid To", "paid_to")
    ]

    for i, (label_text, field_name) in enumerate(labels):
        ttk.Label(form_frame, text=label_text, style="TLabel").grid(row=i, column=0, sticky="w", pady=5, padx=(0, 10))

        if field_name == "date":
            e = DateEntry(form_frame, date_pattern="yyyy-mm-dd", width=23)
        else:
            e = ttk.Entry(form_frame, width=27)

        e.grid(row=i, column=1, pady=5, sticky="w")
        entries[field_name] = e

    # --- Button frame ---
    button_frame = ttk.Frame(main_frame, padding=10)
    button_frame.grid(row=3, column=0, columnspan=4, pady=20)

    def refresh_table():
        tree.delete(*tree.get_children())
        for exp in Expenditure.get_all():
            tree.insert("", "end", values=(
                exp.expense_id,
                exp.description,
                exp.amount,
                exp.date,
                exp.category,
                exp.paid_to
            ))

    def add_expense():
        data = {f: entries[f].get() for f in entries}
        if not validators.validate_numeric(data["amount"], "Amount"):
            return
        try:
            Expenditure.create_expenditure(data)
            refresh_table()
            messagebox.showinfo("Success", "Expense added successfully.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update_expense():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a row to update.")
            return
        exp_id = tree.item(selected[0])["values"][0]
        data = {f: entries[f].get() for f in entries if f != "expense_id"}
        if not validators.validate_numeric(data["amount"], "Amount"):
            return
        try:
            Expenditure.update_expenditure(exp_id, data)
            refresh_table()
            messagebox.showinfo("Success", "Expense updated successfully.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_expense():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a row to delete.")
            return
        exp_id = tree.item(selected[0])["values"][0]
        try:
            Expenditure.delete_expenditure(exp_id)
            refresh_table()
            messagebox.showinfo("Success", "Expense deleted successfully.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            for i, field in enumerate(entries):
                entries[field].delete(0, tk.END)
                entries[field].insert(0, values[i])

    tree.bind("<ButtonRelease-1>", select_row)

    # --- Styled Buttons ---
    ttk.Button(button_frame, text="Add Expense", command=add_expense, style="TButton").grid(row=0, column=0, padx=10)
    ttk.Button(button_frame, text="Update Expense", command=update_expense, style="TButton").grid(row=0, column=1, padx=10)
    ttk.Button(button_frame, text="Delete Expense", command=delete_expense, style="TButton").grid(row=0, column=2, padx=10)

    refresh_table()
    # No separate mainloop here; the single root mainloop runs the app.
