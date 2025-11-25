import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from app.models.daily_expenses import DailyExpense
from app.gui import validators
from app.gui.base_window import BaseWindow

def open_daily_expense_window(parent):
    win = BaseWindow(parent, title="Daily Expenses Management")
    container = win.get_content_frame()

    # --- Section Header ---
    win.add_section("Daily Expense Records")

    # --- Treeview for Expense Records ---
    columns = ("dailyexpense_id", "date", "amount", "type", "payment_mode", "description", "category", "recorded_by")
    tree = ttk.Treeview(container, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=130, anchor="center")
    tree.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=10)

    # --- Form Frame ---
    form_frame = ttk.Frame(container)
    form_frame.grid(row=2, column=0, columnspan=4, pady=15, sticky="ew")

    ttk.Label(form_frame, text="Expense ID").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    id_entry = ttk.Entry(form_frame)
    id_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Date").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    date_entry = DateEntry(form_frame, date_pattern="yyyy-mm-dd")
    date_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Amount").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    amount_entry = ttk.Entry(form_frame)
    amount_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Type").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    type_entry = ttk.Entry(form_frame)
    type_entry.grid(row=3, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Payment Mode").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    mode_combo = ttk.Combobox(form_frame, values=["Cash", "Card", "UPI", "Online"], state="readonly")
    mode_combo.grid(row=4, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Description").grid(row=5, column=0, sticky="w", padx=5, pady=5)
    desc_entry = ttk.Entry(form_frame, width=50)
    desc_entry.grid(row=5, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Category").grid(row=6, column=0, sticky="w", padx=5, pady=5)
    category_entry = ttk.Entry(form_frame)
    category_entry.grid(row=6, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Recorded By").grid(row=7, column=0, sticky="w", padx=5, pady=5)
    recorded_by_entry = ttk.Entry(form_frame)
    recorded_by_entry.grid(row=7, column=1, sticky="ew", padx=5, pady=5)

    # --- Tree Refresh Function ---
    def refresh_tree():
        for r in tree.get_children():
            tree.delete(r)
        for d in DailyExpense.get_all():
            tree.insert("", "end", values=(
                d.dailyexpense_id,
                d.date,
                d.amount,
                d.type,
                d.payment_mode,
                d.description,
                d.category,
                d.recorded_by
            ))

    # --- Add Expense ---
    def add_expense():
        if not validators.validate_numeric(amount_entry.get(), "Amount"):
            return
        data = {
            "dailyexpense_id": id_entry.get(),
            "date": date_entry.get(),
            "amount": amount_entry.get(),
            "type": type_entry.get(),
            "payment_mode": mode_combo.get(),
            "description": desc_entry.get(),
            "category": category_entry.get(),
            "recorded_by": recorded_by_entry.get()
        }
        DailyExpense.create_daily_expense(data)
        refresh_tree()
        messagebox.showinfo("Success", "Expense added successfully.")

    # --- Delete Expense ---
    def delete_expense():
        selected = tree.selection()
        if selected:
            did = tree.item(selected[0])["values"][0]
            DailyExpense.delete_daily_expense(did)
            refresh_tree()
            messagebox.showinfo("Success", "Expense deleted successfully.")

    # --- Select Row ---
    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            id_entry.delete(0, tk.END)
            id_entry.insert(0, values[0])
            date_entry.set_date(values[1])
            amount_entry.delete(0, tk.END)
            amount_entry.insert(0, values[2])
            type_entry.delete(0, tk.END)
            type_entry.insert(0, values[3])
            mode_combo.set(values[4])
            desc_entry.delete(0, tk.END)
            desc_entry.insert(0, values[5])
            category_entry.delete(0, tk.END)
            category_entry.insert(0, values[6])
            recorded_by_entry.delete(0, tk.END)
            recorded_by_entry.insert(0, values[7])

    # --- Update Expense ---
    def update_expense():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select an expense record to update.")
            return
        did = tree.item(selected[0])["values"][0]

        if not validators.validate_numeric(amount_entry.get(), "Amount"):
            return

        data = {
            "date": date_entry.get(),
            "amount": amount_entry.get(),
            "type": type_entry.get(),
            "payment_mode": mode_combo.get(),
            "description": desc_entry.get(),
            "category": category_entry.get(),
            "recorded_by": recorded_by_entry.get()
        }
        DailyExpense.update_daily_expense(did, data)
        refresh_tree()
        messagebox.showinfo("Success", "Expense updated successfully.")

    # --- Bindings and Buttons ---
    tree.bind("<ButtonRelease-1>", select_row)

    btn_frame = ttk.Frame(container)
    btn_frame.grid(row=3, column=0, columnspan=4, pady=10)

    ttk.Button(btn_frame, text="Add Expense", command=add_expense).grid(row=0, column=0, padx=10)
    ttk.Button(btn_frame, text="Delete Expense", command=delete_expense).grid(row=0, column=1, padx=10)
    ttk.Button(btn_frame, text="Update Expense", command=update_expense).grid(row=0, column=2, padx=10)

    # --- Initial Load ---
    refresh_tree()
