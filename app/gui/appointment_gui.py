import tkinter as tk
from tkinter import ttk, messagebox
from app.gui.base_window import BaseWindow
from tkcalendar import DateEntry
from app.models.appointment import Appointment
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.gui import validators
from datetime import datetime

def open_appointment_window(parent):
    win = BaseWindow(parent)
    win.title("Appointment Management")
    container = win.get_content_frame()

    
    columns = ("appointment_id", "patient_id", "doctor_id", "date_time", "status", "notes", "created_by")
    tree = ttk.Treeview(container, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col.replace("_"," ").title())
        tree.column(col, width=130)
    tree.pack(fill="both", expand=True, padx=20, pady=20)

    form_frame = tk.Frame(container)
    form_frame.columnconfigure((0,1,2), weight=1)
    form_frame.pack(padx=40, pady=30)

    tk.Label(form_frame, text="Appointment ID").grid(row=0,column=0, padx=10, pady=5, sticky="w")
    appointment_id_entry = tk.Entry(form_frame)
    appointment_id_entry.grid(row=0,column=1)

    # --- Patient dropdown shows ID + Name ---
    tk.Label(form_frame, text="Patient").grid(row=1,column=0, padx=10, pady=5, sticky="w")
    patient_list = [f"{p.patient_id} - {p.full_name}" for p in Patient.get_all()]
    patient_combo = ttk.Combobox(form_frame, values=patient_list)
    patient_combo.grid(row=1,column=1)

    # --- Doctor dropdown shows ID + Name ---
    tk.Label(form_frame, text="Doctor").grid(row=2,column=0, padx=10, pady=5, sticky="w")
    doctor_list = [f"{d.doctor_id} - {d.full_name}" for d in Doctor.get_all()]
    doctor_combo = ttk.Combobox(form_frame, values=doctor_list)
    doctor_combo.grid(row=2,column=1)

    tk.Label(form_frame, text="Date & Time").grid(row=3,column=0, padx=10, pady=5, sticky="w")
    date_entry = DateEntry(form_frame, date_pattern="yyyy-mm-dd")
    date_entry.grid(row=3,column=1)
    time_entry = tk.Entry(form_frame)
    time_entry.insert(0,"10:30")
    time_entry.grid(row=3,column=2)

    tk.Label(form_frame, text="Status").grid(row=4,column=0, padx=10, pady=5, sticky="w")
    status_combo = ttk.Combobox(form_frame, values=["Scheduled", "Completed", "Cancelled"], state="readonly")
    status_combo.grid(row=4,column=1)

    tk.Label(form_frame, text="Notes").grid(row=5,column=0, padx=10, pady=5, sticky="w")
    notes_entry = tk.Entry(form_frame)
    notes_entry.grid(row=5,column=1)

    tk.Label(form_frame, text="Created By").grid(row=6,column=0, padx=10, pady=5, sticky="w")
    created_by_entry = tk.Entry(form_frame)
    created_by_entry.grid(row=6,column=1)

    def refresh_tree():
        for r in tree.get_children():
            tree.delete(r)
        for appt in Appointment.get_all():
            tree.insert("", "end", values=(
                appt.appointment_id,
                appt.patient_id,
                appt.doctor_id,
                appt.date_time,
                appt.status,
                appt.notes,
                appt.created_by
            ))

    def add_appointment():
        dt_str = f"{date_entry.get()} {time_entry.get()}"
        try:
            datetime.strptime(dt_str, "%Y-%m-%d %H:%M")
        except ValueError:
            messagebox.showerror("Error","Invalid date/time format. Use YYYY-MM-DD HH:MM")
            return
        data = {
            "appointment_id": appointment_id_entry.get(),
            "patient_id": patient_combo.get().split(" - ")[0],
            "doctor_id": doctor_combo.get().split(" - ")[0],
            "date_time": dt_str,
            "status": status_combo.get(),
            "notes": notes_entry.get(),
            "created_by": created_by_entry.get()
        }
        Appointment.create_appointment(data)
        refresh_tree()
        messagebox.showinfo("Success", "Appointment added successfully.")

    def delete_appointment():
        selected = tree.selection()
        if selected:
            aid = tree.item(selected[0])["values"][0]
            Appointment.delete_appointment(aid)
            refresh_tree()
            messagebox.showinfo("Success", "Appointment deleted successfully.")

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            appointment_id_entry.delete(0, tk.END)
            appointment_id_entry.insert(0, values[0])
            
            # Show patient and doctor as "ID - Name"
            patient_obj = next((p for p in Patient.get_all() if p.patient_id == values[1]), None)
            if patient_obj:
                patient_combo.set(f"{patient_obj.patient_id} - {patient_obj.full_name}")

            doctor_obj = next((d for d in Doctor.get_all() if d.doctor_id == values[2]), None)
            if doctor_obj:
                doctor_combo.set(f"{doctor_obj.doctor_id} - {doctor_obj.full_name}")

            dt, tm = values[3].split(" ")
            date_entry.set_date(dt)
            time_entry.delete(0, tk.END)
            time_entry.insert(0, tm)
            status_combo.set(values[4])
            notes_entry.delete(0, tk.END)
            notes_entry.insert(0, values[5])
            created_by_entry.delete(0, tk.END)
            created_by_entry.insert(0, values[6])

    def update_appointment():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select an appointment to update.")
            return
        aid = tree.item(selected[0])["values"][0]
        dt_str = f"{date_entry.get()} {time_entry.get()}"
        try:
            datetime.strptime(dt_str, "%Y-%m-%d %H:%M")
        except ValueError:
            messagebox.showerror("Error","Invalid date/time format. Use YYYY-MM-DD HH:MM")
            return
        data = {
            "patient_id": patient_combo.get().split(" - ")[0],
            "doctor_id": doctor_combo.get().split(" - ")[0],
            "date_time": dt_str,
            "status": status_combo.get(),
            "notes": notes_entry.get(),
            "created_by": created_by_entry.get()
        }
        Appointment.update_appointment(aid, data)
        refresh_tree()
        messagebox.showinfo("Success", "Appointment updated successfully.")

    tree.bind("<ButtonRelease-1>", select_row)

    tk.Button(form_frame, text="Add Appointment", command=add_appointment).grid(row=7,column=0, padx=15, pady=10)
    tk.Button(form_frame, text="Delete Appointment", command=delete_appointment).grid(row=7,column=1, padx=15, pady=10)
    tk.Button(form_frame, text="Update Appointment", command=update_appointment).grid(row=7,column=2, padx=15, pady=10)

    refresh_tree()
