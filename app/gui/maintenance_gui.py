import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from app.models.maintenance import Maintenance
from app.models.equipment import Equipment
from app.gui import validators
from app.gui.base_window import BaseWindow


def open_maintenance_window(parent):
    win = BaseWindow(parent, title="Maintenance Management")

    content = win.get_content_frame()
    win.add_section("Maintenance Management")

    # --- Table Section ---
    columns = (
        "maintenance_id",
        "equipment_id",
        "date",
        "performed_by",
        "details",
        "cost",
        "next_due_date"
    )
    tree = ttk.Treeview(content, columns=columns, show="headings", height=12)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=150, anchor="center")
    tree.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=(0, 20))

    # Scrollbars
    y_scroll = ttk.Scrollbar(content, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=y_scroll.set)
    y_scroll.grid(row=1, column=4, sticky="ns")

    # --- Form Section ---
    form_frame = ttk.Frame(content, padding=20)
    form_frame.grid(row=2, column=0, columnspan=4, sticky="ew")

    ttk.Label(form_frame, text="Maintenance ID:").grid(row=0, column=0, sticky="e", pady=5, padx=5)
    maintenance_id_entry = ttk.Entry(form_frame, width=30)
    maintenance_id_entry.grid(row=0, column=1, pady=5)

    ttk.Label(form_frame, text="Equipment:").grid(row=1, column=0, sticky="e", pady=5, padx=5)
    equipment_combo = ttk.Combobox(
        form_frame,
        values=[f"{e.equipment_id} - {e.name}" for e in Equipment.get_all()],
        width=28
    )
    equipment_combo.grid(row=1, column=1, pady=5)

    ttk.Label(form_frame, text="Date:").grid(row=2, column=0, sticky="e", pady=5, padx=5)
    date_entry = DateEntry(form_frame, date_pattern="yyyy-mm-dd", width=27)
    date_entry.grid(row=2, column=1, pady=5)

    ttk.Label(form_frame, text="Performed By:").grid(row=3, column=0, sticky="e", pady=5, padx=5)
    performed_by_entry = ttk.Entry(form_frame, width=30)
    performed_by_entry.grid(row=3, column=1, pady=5)

    ttk.Label(form_frame, text="Details:").grid(row=4, column=0, sticky="e", pady=5, padx=5)
    details_entry = ttk.Entry(form_frame, width=50)
    details_entry.grid(row=4, column=1, pady=5)

    ttk.Label(form_frame, text="Cost:").grid(row=5, column=0, sticky="e", pady=5, padx=5)
    cost_entry = ttk.Entry(form_frame, width=30)
    cost_entry.grid(row=5, column=1, pady=5)

    ttk.Label(form_frame, text="Next Due Date:").grid(row=6, column=0, sticky="e", pady=5, padx=5)
    next_due_entry = DateEntry(form_frame, date_pattern="yyyy-mm-dd", width=27)
    next_due_entry.grid(row=6, column=1, pady=5)

    # --- Functions ---
    def refresh_tree():
        for r in tree.get_children():
            tree.delete(r)
        for m in Maintenance.get_all():
            tree.insert("", "end", values=(
                m.maintenance_id,
                m.equipment_id,
                m.date,
                m.performed_by,
                m.details,
                m.cost,
                m.next_due_date
            ))

    def add_maintenance():
        if not validators.validate_numeric(cost_entry.get(), "Cost"):
            return
        data = {
            "maintenance_id": maintenance_id_entry.get(),
            "equipment_id": equipment_combo.get().split(" - ")[0],
            "date": date_entry.get(),
            "performed_by": performed_by_entry.get(),
            "details": details_entry.get(),
            "cost": cost_entry.get(),
            "next_due_date": next_due_entry.get()
        }
        Maintenance.create_maintenance(data)
        refresh_tree()
        messagebox.showinfo("Success", "Maintenance record added successfully.")

    def delete_maintenance():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a record to delete.")
            return
        mid = tree.item(selected[0])["values"][0]
        Maintenance.delete_maintenance(mid)
        refresh_tree()
        messagebox.showinfo("Success", "Maintenance record deleted successfully.")

    def update_maintenance():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a record to update.")
            return
        mid = tree.item(selected[0])["values"][0]
        if not validators.validate_numeric(cost_entry.get(), "Cost"):
            return
        data = {
            "equipment_id": equipment_combo.get().split(" - ")[0],
            "date": date_entry.get(),
            "performed_by": performed_by_entry.get(),
            "details": details_entry.get(),
            "cost": cost_entry.get(),
            "next_due_date": next_due_entry.get()
        }
        Maintenance.update_maintenance(mid, data)
        refresh_tree()
        messagebox.showinfo("Success", "Maintenance record updated successfully.")

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            maintenance_id_entry.delete(0, tk.END)
            maintenance_id_entry.insert(0, values[0])
            eq_obj = next((e for e in Equipment.get_all() if e.equipment_id == values[1]), None)
            if eq_obj:
                equipment_combo.set(f"{eq_obj.equipment_id} - {eq_obj.name}")
            date_entry.set_date(values[2])
            performed_by_entry.delete(0, tk.END)
            performed_by_entry.insert(0, values[3])
            details_entry.delete(0, tk.END)
            details_entry.insert(0, values[4])
            cost_entry.delete(0, tk.END)
            cost_entry.insert(0, values[5])
            next_due_entry.set_date(values[6])

    tree.bind("<ButtonRelease-1>", select_row)

    # --- Buttons ---
    button_frame = ttk.Frame(content)
    button_frame.grid(row=3, column=0, columnspan=4, pady=20)

    ttk.Button(button_frame, text="Add Maintenance", command=add_maintenance).grid(row=0, column=0, padx=10)
    ttk.Button(button_frame, text="Update Maintenance", command=update_maintenance).grid(row=0, column=1, padx=10)
    ttk.Button(button_frame, text="Delete Maintenance", command=delete_maintenance).grid(row=0, column=2, padx=10)

    refresh_tree()
