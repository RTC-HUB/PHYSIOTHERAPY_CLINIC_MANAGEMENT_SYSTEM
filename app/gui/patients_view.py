import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
from app.models.patient import Patient
from app.gui import validators
from app.gui.base_window import BaseWindow


def open_patients_window(parent):
    win = BaseWindow(parent, title="Patient Management")

    content = win.get_content_frame()
    win.add_section("Patient Management")

    # --- Treeview (Top Section) ---
    columns = (
        "patient_id", "full_name", "age", "gender",
        "phone_number", "email", "address",
        "medical_history", "emergency_contact"
    )
    tree = ttk.Treeview(content, columns=columns, show="headings", height=12)
    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=130, anchor="center")
    tree.grid(row=1, column=0, columnspan=5, sticky="nsew", pady=(0, 20))

    # Scrollbar
    y_scroll = ttk.Scrollbar(content, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=y_scroll.set)
    y_scroll.grid(row=1, column=5, sticky="ns")

    # --- Form Section ---
    form_frame = ttk.Frame(content, padding=20)
    form_frame.grid(row=2, column=0, columnspan=5, sticky="ew")

    fields = [
        "patient_id", "full_name", "age", "gender",
        "phone_number", "email", "address",
        "medical_history", "emergency_contact"
    ]
    entries = {}

    for i, f in enumerate(fields):
        ttk.Label(form_frame, text=f.replace("_", " ").title() + ":").grid(row=i, column=0, sticky="e", pady=5, padx=5)
        e = ttk.Entry(form_frame, width=40)
        e.grid(row=i, column=1, pady=5, padx=5, sticky="w")
        entries[f] = e

    # --- Image Upload ---
    img_label = ttk.Label(form_frame)
    img_label.grid(row=0, column=2, rowspan=5, padx=40, pady=10)
    patient_image_path = [None]

    def upload_image():
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
        if path:
            img = Image.open(path).resize((150, 150))
            img_tk = ImageTk.PhotoImage(img)
            img_label.config(image=img_tk)
            img_label.image = img_tk
            patient_image_path[0] = path

    upload_btn = ttk.Button(form_frame, text="Upload Photo", command=upload_image)
    upload_btn.grid(row=8, column=2, pady=10)

    # --- Functions ---
    def load_data(patients=None):
        for row in tree.get_children():
            tree.delete(row)
        if patients is None:
            patients = Patient.get_all()
        for p in patients:
            tree.insert("", "end", values=(
                p.patient_id, p.full_name, p.age, p.gender,
                p.phone_number, p.email, p.address,
                p.medical_history, p.emergency_contact
            ))

    def add_patient():
        data = {f: entries[f].get() for f in fields}
        if not validators.validate_email(data["email"]) or not validators.validate_phone(data["phone_number"]):
            return
        if not validators.validate_numeric(data["age"], "Age"):
            return
        Patient.create_patient(data)
        load_data()
        messagebox.showinfo("Success", "Patient added successfully.")

    def delete_patient():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a patient to delete.")
            return
        pid = tree.item(selected[0])["values"][0]
        Patient.delete_patient(pid)
        load_data()
        messagebox.showinfo("Success", "Patient deleted successfully.")

    def update_patient():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a patient to update.")
            return
        pid = tree.item(selected[0])["values"][0]
        data = {f: entries[f].get() for f in fields if f != "patient_id"}
        if not validators.validate_email(data["email"]) or not validators.validate_phone(data["phone_number"]):
            return
        if not validators.validate_numeric(data["age"], "Age"):
            return
        Patient.update_patient(pid, data)
        load_data()
        messagebox.showinfo("Success", "Patient updated successfully.")

    def select_row(event):
        selected = tree.focus()
        if selected:
            values = tree.item(selected)["values"]
            for i, f in enumerate(fields):
                entries[f].delete(0, tk.END)
                entries[f].insert(0, values[i])

    tree.bind("<ButtonRelease-1>", select_row)

    # --- Buttons Section ---
    button_frame = ttk.Frame(content, padding=10)
    button_frame.grid(row=3, column=0, columnspan=5, pady=20)

    ttk.Button(button_frame, text="Add Patient", command=add_patient).grid(row=0, column=0, padx=15)
    ttk.Button(button_frame, text="Update Patient", command=update_patient).grid(row=0, column=1, padx=15)
    ttk.Button(button_frame, text="Delete Patient", command=delete_patient).grid(row=0, column=2, padx=15)

    load_data()
