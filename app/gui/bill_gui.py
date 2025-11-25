# bill_gui.py
import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from app.models.bill import Bill
from app.models.patient import Patient
from app.gui import validators
from app.gui.base_window import BaseWindow


def open_bill_window(parent):
    # Create window using BaseWindow
    win = BaseWindow(parent, "Bill Management")

    # Get main content frame
    container = win.get_content_frame()

    # Add section title
    win.add_section("Bill Management")

    # --- Table Section ---
    columns = ("bill_id", "patient_id", "total_amount", "date", "payment_status", "payment_mode", "discount")
    tree = ttk.Treeview(container, columns=columns, show="headings", height=12)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=130, anchor="center")
    tree.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=(10, 20))

    # Scrollbar
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=1, column=4, sticky="ns")

    # --- Form Section ---
    form_frame = ttk.Frame(container)
    form_frame.grid(row=2, column=0, columnspan=4, sticky="ew", pady=20)
    form_frame.columnconfigure((0, 1, 2, 3), weight=1)

    ttk.Label(form_frame, text="Bill ID:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
    bill_id_entry = ttk.Entry(form_frame, width=25)
    bill_id_entry.grid(row=0, column=1, sticky="w", padx=5, pady=5)

    ttk.Label(form_frame, text="Patient:").grid(row=0, column=2, sticky="e", padx=5, pady=5)
    patient_combo = ttk.Combobox(
        form_frame,
        values=[f"{p.patient_id} - {p.full_name}" for p in Patient.get_all()],
        state="readonly",
        width=25
    )
    patient_combo.grid(row=0, column=3, sticky="w", padx=5, pady=5)

    ttk.Label(form_frame, text="Total Amount:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
    total_entry = ttk.Entry(form_frame, width=25)
    total_entry.grid(row=1, column=1, sticky="w", padx=5, pady=5)

    ttk.Label(form_frame, text="Date:").grid(row=1, column=2, sticky="e", padx=5, pady=5)
    date_entry = DateEntry(form_frame, date_pattern="yyyy-mm-dd", width=22)
    date_entry.grid(row=1, column=3, sticky="w", padx=5, pady=5)

    ttk.Label(form_frame, text="Payment Status:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
    status_combo = ttk.Combobox(form_frame, values=["Paid", "Pending", "Cancelled"], state="readonly", width=25)
    status_combo.grid(row=2, column=1, sticky="w", padx=5, pady=5)

    ttk.Label(form_frame, text="Payment Mode:").grid(row=2, column=2, sticky="e", padx=5, pady=5)
    mode_combo = ttk.Combobox(form_frame, values=["Cash", "Card", "Online"], state="readonly", width=25)
    mode_combo.grid(row=2, column=3, sticky="w", padx=5, pady=5)

    ttk.Label(form_frame, text="Discount:").grid(row=3, column=0, sticky="e", padx=5, pady=5)
    discount_entry = ttk.Entry(form_frame, width=25)
    discount_entry.grid(row=3, column=1, sticky="w", padx=5, pady=5)

    # --- Button Section ---
    button_frame = ttk.Frame(container)
    button_frame.grid(row=3, column=0, columnspan=4, pady=20)
    button_frame.columnconfigure((0, 1, 2), weight=1)

    add_btn = ttk.Button(button_frame, text="Add Bill")
    delete_btn = ttk.Button(button_frame, text="Delete Bill")
    update_btn = ttk.Button(button_frame, text="Update Bill")

    add_btn.grid(row=0, column=0, padx=10, ipadx=10)
    delete_btn.grid(row=0, column=1, padx=10, ipadx=10)
    update_btn.grid(row=0, column=2, padx=10, ipadx=10)

    # --- Functions ---
    def refresh_tree():
        for r in tree.get_children():
            tree.delete(r)
        for b in Bill.get_all():
            tree.insert("", "end", values=(
                b.bill_id,
                b.patient_id,
                b.total_amount,
                b.date,
                b.payment_status,
                b.payment_mode,
                b.discount
            ))

    def add_bill():
        if not validators.validate_numeric(total_entry.get(), "Total Amount"):
            return
        if not validators.validate_numeric(discount_entry.get(), "Discount"):
            return
        data = {
            "bill_id": bill_id_entry.get(),
            "patient_id": patient_combo.get().split(" - ")[0],
            "total_amount": total_entry.get(),
            "date": date_entry.get(),
            "payment_status": status_combo.get(),
            "payment_mode": mode_combo.get(),
            "discount": discount_entry.get()
        }
        Bill.create_bill(data)
        refresh_tree()
        messagebox.showinfo("Success", "Bill added successfully.")

    def delete_bill():
        selected = tree.selection()
        if selected:
            bid = tree.item(selected[0])["values"][0]
            Bill.delete_bill(bid)
            refresh_tree()
            messagebox.showinfo("Success", "Bill deleted successfully.")

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            bill_id_entry.delete(0, tk.END)
            bill_id_entry.insert(0, values[0])

            patient_obj = next((p for p in Patient.get_all() if p.patient_id == values[1]), None)
            if patient_obj:
                patient_combo.set(f"{patient_obj.patient_id} - {patient_obj.full_name}")

            total_entry.delete(0, tk.END)
            total_entry.insert(0, values[2])
            date_entry.set_date(values[3])
            status_combo.set(values[4])
            mode_combo.set(values[5])
            discount_entry.delete(0, tk.END)
            discount_entry.insert(0, values[6])

    def update_bill():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a bill to update.")
            return
        bid = tree.item(selected[0])["values"][0]
        if not validators.validate_numeric(total_entry.get(), "Total Amount"):
            return
        if not validators.validate_numeric(discount_entry.get(), "Discount"):
            return
        data = {
            "patient_id": patient_combo.get().split(" - ")[0],
            "total_amount": total_entry.get(),
            "date": date_entry.get(),
            "payment_status": status_combo.get(),
            "payment_mode": mode_combo.get(),
            "discount": discount_entry.get()
        }
        Bill.update_bill(bid, data)
        refresh_tree()
        messagebox.showinfo("Success", "Bill updated successfully.")

    # Bind actions
    tree.bind("<ButtonRelease-1>", select_row)
    add_btn.config(command=add_bill)
    delete_btn.config(command=delete_bill)
    update_btn.config(command=update_bill)

    refresh_tree()
