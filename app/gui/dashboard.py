import tkinter as tk
from tkinter import ttk
from app.gui.base_window import BaseWindow
from app.gui import (
    doctors_view, patients_view, employees_view, equipment_view,
    expenditure_gui, appointment_gui, consultation_gui,
    bill_gui, maintenance_gui, daily_expense_gui, reports_gui
)


def open_dashboard(root, role, full_name):
    from app.gui.login_window import open_login_window  # delayed import to avoid circular import

    # Create Dashboard as a Toplevel attached to the existing root
    dashboard = BaseWindow(root, title=f"Dashboard - {role}")

    # When user closes the Dashboard, terminate app completely
    dashboard.protocol("WM_DELETE_WINDOW", root.quit)

    content = dashboard.get_content_frame()

    # --- Welcome label ---
    welcome_label = ttk.Label(
        content,
        text=f"Welcome, {full_name}",
        font=("Helvetica", 18, "bold"),
        anchor="center"
    )
    welcome_label.grid(row=0, column=0, columnspan=2, pady=(10, 20), sticky="ew")

    # --- Menu items by role ---
    menu_items = [
        ("Doctors", doctors_view.open_doctors_window, ["Admin"]),
        ("Patients", patients_view.open_patients_window, ["Admin", "Receptionist", "Therapist"]),
        ("Employees", employees_view.open_employees_window, ["Admin"]),
        ("Equipment", equipment_view.open_equipment_window, ["Admin", "Therapist"]),
        ("Expenditure", expenditure_gui.open_expenditure_window, ["Admin"]),
        ("Appointments", appointment_gui.open_appointment_window, ["Admin", "Receptionist", "Therapist"]),
        ("Consultation", consultation_gui.open_consultation_window, ["Therapist"]),
        ("Billing", bill_gui.open_bill_window, ["Admin", "Receptionist"]),
        ("Maintenance", maintenance_gui.open_maintenance_window, ["Admin", "Therapist"]),
        ("Daily Expenses", daily_expense_gui.open_daily_expense_window, ["Admin"]),
        ("Reports & Analytics", reports_gui.open_reports_window, ["Admin"])
    ]

    # --- Buttons frame ---
    button_frame = ttk.Frame(content)
    button_frame.grid(row=1, column=0, columnspan=2, pady=10, sticky="nsew")

    button_frame.columnconfigure(0, weight=1)
    button_frame.columnconfigure(1, weight=1)

    # Create dashboard buttons dynamically
    row, col = 0, 0
    for text, func, roles in menu_items:
        if role in roles:
            btn = ttk.Button(button_frame, text=text, command=lambda f=func: f(dashboard))
            btn.grid(row=row, column=col, padx=10, pady=8, sticky="ew")

            col += 1
            if col > 1:
                col = 0
                row += 1

    # --- Logout button ---
    def logout():
        dashboard.destroy()
        open_login_window(root)  # Go back to login screen

    logout_btn = ttk.Button(content, text="Logout", command=logout)
    logout_btn.grid(row=3, column=0, columnspan=2, pady=30, sticky="ew")

    # No separate mainloop; the single root mainloop runs the app.
