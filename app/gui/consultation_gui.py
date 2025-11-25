import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from app.gui.base_window import BaseWindow
from app.models.consultation import Consultation
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.gui import validators

def open_consultation_window(parent):
    win = BaseWindow(parent, title="Consultation Management")
    container = win.get_content_frame()

    # --- Section Header ---
    win.add_section("Consultation Records")

    # --- Treeview for Consultation Records ---
    columns = ("consultation_id", "patient_id", "doctor_id", "date", "diagnosis", "treatment", "fee")
    tree = ttk.Treeview(container, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=130, anchor="center")
    tree.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=10)

    # --- Form Frame ---
    form_frame = ttk.Frame(container)
    form_frame.grid(row=2, column=0, columnspan=4, pady=10, sticky="ew")

    ttk.Label(form_frame, text="Consultation ID").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    consultation_id_entry = ttk.Entry(form_frame)
    consultation_id_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Patient").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    patient_combo = ttk.Combobox(form_frame, values=[f"{p.patient_id} - {p.full_name}" for p in Patient.get_all()])
    patient_combo.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Doctor").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    doctor_combo = ttk.Combobox(form_frame, values=[f"{d.doctor_id} - {d.full_name}" for d in Doctor.get_all()])
    doctor_combo.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Date").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    date_entry = DateEntry(form_frame, date_pattern="yyyy-mm-dd")
    date_entry.grid(row=3, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Diagnosis").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    diagnosis_entry = ttk.Entry(form_frame)
    diagnosis_entry.grid(row=4, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Treatment").grid(row=5, column=0, sticky="w", padx=5, pady=5)
    treatment_entry = ttk.Entry(form_frame)
    treatment_entry.grid(row=5, column=1, sticky="ew", padx=5, pady=5)

    ttk.Label(form_frame, text="Fee").grid(row=6, column=0, sticky="w", padx=5, pady=5)
    fee_entry = ttk.Entry(form_frame)
    fee_entry.grid(row=6, column=1, sticky="ew", padx=5, pady=5)

    # --- Functions ---
    def refresh_tree():
        for r in tree.get_children():
            tree.delete(r)
        for c in Consultation.get_all():
            tree.insert("", "end", values=(
                c.consultation_id,
                c.patient_id,
                c.doctor_id,
                c.date,
                c.diagnosis,
                c.treatment,
                c.fee
            ))

    def add_consultation():
        if not validators.validate_numeric(fee_entry.get(), "Fee"):
            return
        data = {
            "consultation_id": consultation_id_entry.get(),
            "patient_id": patient_combo.get().split(" - ")[0],
            "doctor_id": doctor_combo.get().split(" - ")[0],
            "date": date_entry.get(),
            "diagnosis": diagnosis_entry.get(),
            "treatment": treatment_entry.get(),
            "fee": fee_entry.get()
        }
        Consultation.create_consultation(data)
        refresh_tree()
        messagebox.showinfo("Success", "Consultation record added successfully.")

    def delete_consultation():
        selected = tree.selection()
        if selected:
            cid = tree.item(selected[0])["values"][0]
            Consultation.delete_consultation(cid)
            refresh_tree()
            messagebox.showinfo("Success", "Consultation record deleted successfully.")

    def update_consultation():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a consultation record to update.")
            return
        cid = tree.item(selected[0])["values"][0]
        if not validators.validate_numeric(fee_entry.get(), "Fee"):
            return
        data = {
            "patient_id": patient_combo.get().split(" - ")[0],
            "doctor_id": doctor_combo.get().split(" - ")[0],
            "date": date_entry.get(),
            "diagnosis": diagnosis_entry.get(),
            "treatment": treatment_entry.get(),
            "fee": fee_entry.get()
        }
        Consultation.update_consultation(cid, data)
        refresh_tree()
        messagebox.showinfo("Success", "Consultation record updated successfully.")

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            consultation_id_entry.delete(0, tk.END)
            consultation_id_entry.insert(0, values[0])

            patient_obj = next((p for p in Patient.get_all() if p.patient_id == values[1]), None)
            if patient_obj:
                patient_combo.set(f"{patient_obj.patient_id} - {patient_obj.full_name}")

            doctor_obj = next((d for d in Doctor.get_all() if d.doctor_id == values[2]), None)
            if doctor_obj:
                doctor_combo.set(f"{doctor_obj.doctor_id} - {doctor_obj.full_name}")

            date_entry.set_date(values[3])
            diagnosis_entry.delete(0, tk.END)
            diagnosis_entry.insert(0, values[4])
            treatment_entry.delete(0, tk.END)
            treatment_entry.insert(0, values[5])
            fee_entry.delete(0, tk.END)
            fee_entry.insert(0, values[6])

    tree.bind("<ButtonRelease-1>", select_row)

    # --- Buttons ---
    btn_frame = ttk.Frame(container)
    btn_frame.grid(row=3, column=0, columnspan=4, pady=15)

    ttk.Button(btn_frame, text="Add Consultation", command=add_consultation).grid(row=0, column=0, padx=10)
    ttk.Button(btn_frame, text="Delete Consultation", command=delete_consultation).grid(row=0, column=1, padx=10)
    ttk.Button(btn_frame, text="Update Consultation", command=update_consultation).grid(row=0, column=2, padx=10)

    # --- Load Data ---
    refresh_tree()
