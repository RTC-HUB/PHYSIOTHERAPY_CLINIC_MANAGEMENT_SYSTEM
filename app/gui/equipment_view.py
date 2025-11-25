import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from app.models.equipment import Equipment
from app.gui import validators
from app.gui.base_window import BaseWindow

def open_equipment_window(parent):
    # Create themed base window
    win = BaseWindow(parent, title="Equipment Management")
    main_frame = win.get_content_frame()
    win.add_section("Manage Equipment Details")

    # --- Treeview setup ---
    columns = (
        "equipment_id", "name", "quantity",
        "equipment_condition", "purchase_date",
        "last_maintenance", "warranty_expiry"
    )

    tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=12)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, anchor="center", width=150)
    tree.grid(row=1, column=0, columnspan=3, sticky="nsew", pady=(0, 20))

    # Add scrollbars
    y_scroll = ttk.Scrollbar(main_frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=y_scroll.set)
    y_scroll.grid(row=1, column=3, sticky="ns")

    # --- Form frame ---
    form_frame = ttk.Frame(main_frame, padding=20, style="TFrame")
    form_frame.grid(row=2, column=0, columnspan=4, sticky="ew", pady=10)

    entries = {}
    conditions = ["Good", "Needs Repair", "Broken"]

    # --- Form fields ---
    for i, f in enumerate(columns):
        ttk.Label(form_frame, text=f.replace("_", " ").title(), style="TLabel").grid(row=i, column=0, sticky="w", pady=5, padx=(0, 10))

        if f == "equipment_condition":
            e = ttk.Combobox(form_frame, values=conditions, state="readonly", width=25)
        elif f in ("purchase_date", "last_maintenance", "warranty_expiry"):
            e = DateEntry(form_frame, date_pattern="yyyy-mm-dd", width=23)
        else:
            e = ttk.Entry(form_frame, width=27)

        e.grid(row=i, column=1, pady=5, sticky="w")
        entries[f] = e

    # --- Button frame ---
    button_frame = ttk.Frame(main_frame, padding=10, style="TFrame")
    button_frame.grid(row=3, column=0, columnspan=4, pady=20)

    def refresh_tree():
        tree.delete(*tree.get_children())
        for eq in Equipment.get_all():
            tree.insert("", "end", values=(
                eq.equipment_id,
                eq.name,
                eq.quantity,
                eq.equipment_condition,
                eq.purchase_date,
                eq.last_maintenance,
                eq.warranty_expiry
            ))

    def add_equipment():
        data = {f: entries[f].get() for f in columns}
        if not validators.validate_numeric(data["quantity"], "Quantity"):
            return
        Equipment.create_equipment(data)
        refresh_tree()
        messagebox.showinfo("Success", "Equipment added successfully.")

    def delete_equipment():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select equipment to delete.")
            return
        eid = tree.item(selected[0])["values"][0]
        Equipment.delete_equipment(eid)
        refresh_tree()
        messagebox.showinfo("Success", "Equipment deleted successfully.")

    def update_equipment():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select an equipment to update.")
            return
        eid = tree.item(selected[0])["values"][0]
        data = {f: entries[f].get() for f in columns if f != "equipment_id"}
        if not validators.validate_numeric(data["quantity"], "Quantity"):
            return
        Equipment.update_equipment(eid, data)
        refresh_tree()
        messagebox.showinfo("Success", "Equipment updated successfully.")

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            for i, f in enumerate(columns):
                entries[f].delete(0, tk.END)
                entries[f].insert(0, values[i])

    tree.bind("<ButtonRelease-1>", select_row)

    # --- Styled Buttons ---
    ttk.Button(button_frame, text="Add Equipment", command=add_equipment, style="TButton").grid(row=0, column=0, padx=10)
    ttk.Button(button_frame, text="Update Equipment", command=update_equipment, style="TButton").grid(row=0, column=1, padx=10)
    ttk.Button(button_frame, text="Delete Equipment", command=delete_equipment, style="TButton").grid(row=0, column=2, padx=10)

    refresh_tree()
    # No separate mainloop here; the single root mainloop runs the app.
