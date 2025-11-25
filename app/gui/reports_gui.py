import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
from datetime import datetime
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from tkcalendar import DateEntry

from app.models.patient import Patient
from app.models.appointment import Appointment
from app.models.consultation import Consultation
from app.models.bill import Bill
from app.models.maintenance import Maintenance
from app.models.daily_expenses import DailyExpense
from app.gui.base_window import BaseWindow


def open_reports_window(parent):
    win = BaseWindow(parent, title="Reports & Analytics")
    content = win.get_content_frame()
    win.add_section("Reports & Analytics")

    # Notebook for multiple report sections
    notebook = ttk.Notebook(content)
    notebook.grid(row=0, column=0, sticky="nsew", padx=20, pady=10)

    today = datetime.today().date()

    def export_to_excel(df):
        filename = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel", "*.xlsx")])
        if filename:
            df.to_excel(filename, index=False, engine="xlsxwriter")
            messagebox.showinfo("Export", f"Report exported as {filename}")

    # ---------- Patients Tab ----------
    frame_patients = ttk.Frame(notebook, padding=20)
    notebook.add(frame_patients, text="Patients")

    patients_list = Patient.get_all()
    patients_df = pd.DataFrame([{
        "Patient ID": p.patient_id,
        "Full Name": p.full_name,
        "Age": p.age,
        "Gender": p.gender,
        "Phone": p.phone_number,
        "Email": p.email,
        "Address": p.address,
        "Medical History": p.medical_history,
        "Emergency Contact": p.emergency_contact
    } for p in patients_list])

    ttk.Label(frame_patients, text=f"Total Patients: {len(patients_df)}", font=("Helvetica", 14, "bold")).pack(pady=10)
    ttk.Button(frame_patients, text="Export Patients Report", command=lambda: export_to_excel(patients_df)).pack(pady=5)

    # ---------- Appointments Tab ----------
    frame_appt = ttk.Frame(notebook, padding=20)
    notebook.add(frame_appt, text="Appointments")

    appt_list = Appointment.get_all()
    appt_df = pd.DataFrame([{
        "Appointment ID": a.appointment_id,
        "Patient ID": a.patient_id,
        "Doctor ID": a.doctor_id,
        "Date Time": a.date_time,
        "Status": a.status,
        "Notes": a.notes,
        "Created By": a.created_by
    } for a in appt_list])
    appt_df["Date Time"] = pd.to_datetime(appt_df["Date Time"], errors="coerce")

    ttk.Label(frame_appt, text="Start Date").pack()
    start_appt = DateEntry(frame_appt, date_pattern="yyyy-mm-dd")
    start_appt.pack()
    ttk.Label(frame_appt, text="End Date").pack()
    end_appt = DateEntry(frame_appt, date_pattern="yyyy-mm-dd")
    end_appt.pack()

    chart_appt_container = ttk.Frame(frame_appt)
    chart_appt_container.pack(fill="both", expand=True, pady=10)

    def update_appt_chart():
        for widget in chart_appt_container.winfo_children():
            widget.destroy()
        try:
            start = pd.to_datetime(start_appt.get())
            end = pd.to_datetime(end_appt.get())
            filtered = appt_df[(appt_df["Date Time"] >= start) & (appt_df["Date Time"] <= end)]
            if filtered.empty:
                messagebox.showinfo("Info", "No appointments in selected range.")
                return
            counts = filtered["Status"].value_counts()
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
            ax.set_title("Appointment Status Distribution")
            canvas = FigureCanvasTkAgg(fig, master=chart_appt_container)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    ttk.Button(frame_appt, text="Filter & Show Chart", command=update_appt_chart).pack(pady=10)
    ttk.Button(frame_appt, text="Export Appointments Report", command=lambda: export_to_excel(appt_df)).pack(pady=5)

    # ---------- Billing Tab ----------
    frame_bills = ttk.Frame(notebook, padding=20)
    notebook.add(frame_bills, text="Billing")

    bills_list = Bill.get_all()
    bills_df = pd.DataFrame([{
        "Bill ID": b.bill_id,
        "Patient ID": b.patient_id,
        "Total Amount": b.total_amount,
        "Date": b.date,
        "Payment Status": b.payment_status,
        "Payment Mode": b.payment_mode,
        "Discount": b.discount
    } for b in bills_list])
    bills_df["Date"] = pd.to_datetime(bills_df["Date"], errors="coerce")

    ttk.Label(frame_bills, text="Start Date").pack()
    start_bill = DateEntry(frame_bills, date_pattern="yyyy-mm-dd")
    start_bill.pack()
    ttk.Label(frame_bills, text="End Date").pack()
    end_bill = DateEntry(frame_bills, date_pattern="yyyy-mm-dd")
    end_bill.pack()

    chart_bill_container = ttk.Frame(frame_bills)
    chart_bill_container.pack(fill="both", expand=True, pady=10)

    def update_bills_chart():
        for widget in chart_bill_container.winfo_children():
            widget.destroy()
        try:
            start = pd.to_datetime(start_bill.get())
            end = pd.to_datetime(end_bill.get())
            filtered = bills_df[(bills_df["Date"] >= start) & (bills_df["Date"] <= end)]
            if filtered.empty:
                messagebox.showinfo("Info", "No billing data in selected range.")
                return
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.bar(filtered["Date"], filtered["Total Amount"], color="steelblue")
            ax.set_title("Billing Over Time")
            ax.set_xlabel("Date")
            ax.set_ylabel("Amount (₹)")
            canvas = FigureCanvasTkAgg(fig, master=chart_bill_container)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    ttk.Button(frame_bills, text="Filter & Show Chart", command=update_bills_chart).pack(pady=10)
    ttk.Button(frame_bills, text="Export Billing Report", command=lambda: export_to_excel(bills_df)).pack(pady=5)

    # ---------- Daily Expenses Tab ----------
    frame_expense = ttk.Frame(notebook, padding=20)
    notebook.add(frame_expense, text="Daily Expenses")

    exp_list = DailyExpense.get_all()
    expense_df = pd.DataFrame([{
        "Expense ID": e.dailyexpense_id,
        "Date": e.date,
        "Amount": e.amount,
        "Description": e.description
    } for e in exp_list])
    expense_df["Date"] = pd.to_datetime(expense_df["Date"], errors="coerce")

    ttk.Label(frame_expense, text="Start Date").pack()
    start_exp = DateEntry(frame_expense, date_pattern="yyyy-mm-dd")
    start_exp.pack()
    ttk.Label(frame_expense, text="End Date").pack()
    end_exp = DateEntry(frame_expense, date_pattern="yyyy-mm-dd")
    end_exp.pack()

    chart_exp_container = ttk.Frame(frame_expense)
    chart_exp_container.pack(fill="both", expand=True, pady=10)

    def update_exp_chart():
        for widget in chart_exp_container.winfo_children():
            widget.destroy()
        try:
            start = pd.to_datetime(start_exp.get())
            end = pd.to_datetime(end_exp.get())
            filtered = expense_df[(expense_df["Date"] >= start) & (expense_df["Date"] <= end)]
            if filtered.empty:
                messagebox.showinfo("Info", "No expenses found in range.")
                return
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.bar(filtered["Date"], filtered["Amount"], color="tomato")
            ax.set_title("Daily Expenses")
            ax.set_xlabel("Date")
            ax.set_ylabel("Amount (₹)")
            canvas = FigureCanvasTkAgg(fig, master=chart_exp_container)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    ttk.Button(frame_expense, text="Filter & Show Chart", command=update_exp_chart).pack(pady=10)
    ttk.Button(frame_expense, text="Export Expenses Report", command=lambda: export_to_excel(expense_df)).pack(pady=5)

    # ---------- Maintenance Tab ----------
    frame_maint = ttk.Frame(notebook, padding=20)
    notebook.add(frame_maint, text="Maintenance")

    maint_list = Maintenance.get_all()
    maint_df = pd.DataFrame([{
        "Maintenance ID": m.maintenance_id,
        "Equipment ID": m.equipment_id,
        "Cost": m.cost,
        "Date": m.date,
        "Details": m.details
    } for m in maint_list])
    maint_df["Date"] = pd.to_datetime(maint_df["Date"], errors="coerce")

    ttk.Label(frame_maint, text="Start Date").pack()
    start_maint = DateEntry(frame_maint, date_pattern="yyyy-mm-dd")
    start_maint.pack()
    ttk.Label(frame_maint, text="End Date").pack()
    end_maint = DateEntry(frame_maint, date_pattern="yyyy-mm-dd")
    end_maint.pack()

    chart_maint_container = ttk.Frame(frame_maint)
    chart_maint_container.pack(fill="both", expand=True, pady=10)

    def update_maint_chart():
        for widget in chart_maint_container.winfo_children():
            widget.destroy()
        try:
            start = pd.to_datetime(start_maint.get())
            end = pd.to_datetime(end_maint.get())
            filtered = maint_df[(maint_df["Date"] >= start) & (maint_df["Date"] <= end)]
            if filtered.empty:
                messagebox.showinfo("Info", "No maintenance records found.")
                return
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.bar(filtered["Date"], filtered["Cost"], color="goldenrod")
            ax.set_title("Maintenance Costs Over Time")
            ax.set_xlabel("Date")
            ax.set_ylabel("Cost (₹)")
            canvas = FigureCanvasTkAgg(fig, master=chart_maint_container)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    ttk.Button(frame_maint, text="Filter & Show Chart", command=update_maint_chart).pack(pady=10)
    ttk.Button(frame_maint, text="Export Maintenance Report", command=lambda: export_to_excel(maint_df)).pack(pady=5)

    # ---------- Consultations Tab ----------
    frame_cons = ttk.Frame(notebook, padding=20)
    notebook.add(frame_cons, text="Consultations")

    cons_list = Consultation.get_all()
    cons_df = pd.DataFrame([{
        "Form ID": c.form_id,
        "Appointment ID": c.appointment_id,
        "Symptoms": c.symptoms,
        "Diagnosis": c.diagnosis,
        "Treatment Plan": c.treatment_plan,
        "Follow Up Required": c.follow_up_required,
        "Therapist Comments": c.therapist_comments
    } for c in cons_list])

    ttk.Label(frame_cons, text="Filter by Follow-Up Required").pack()
    follow_up_combo = ttk.Combobox(frame_cons, values=["All", "Yes", "No"], state="readonly")
    follow_up_combo.current(0)
    follow_up_combo.pack(pady=5)

    chart_cons_container = ttk.Frame(frame_cons)
    chart_cons_container.pack(fill="both", expand=True, pady=10)

    def update_cons_chart():
        for widget in chart_cons_container.winfo_children():
            widget.destroy()
        try:
            filtered = cons_df.copy()
            sel = follow_up_combo.get()
            if sel != "All":
                filtered = filtered[filtered["Follow Up Required"] == sel]
            if filtered.empty:
                messagebox.showinfo("Info", "No consultations for selected filter.")
                return
            counts = filtered["Follow Up Required"].value_counts()
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.bar(counts.index, counts.values, color="skyblue")
            ax.set_title("Consultations Follow-Up Status")
            ax.set_xlabel("Follow-Up Required")
            ax.set_ylabel("Count")
            canvas = FigureCanvasTkAgg(fig, master=chart_cons_container)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    ttk.Button(frame_cons, text="Filter & Show Chart", command=update_cons_chart).pack(pady=10)
    ttk.Button(frame_cons, text="Export Consultations Report", command=lambda: export_to_excel(cons_df)).pack(pady=5)

    # ---------- Financial Summary Tab ----------
    frame_fin = ttk.Frame(notebook, padding=20)
    notebook.add(frame_fin, text="Financial Summary")

    total_income = bills_df["Total Amount"].sum()
    total_expense = expense_df["Amount"].sum()
    total_maint = maint_df["Cost"].sum()
    net_profit = total_income - total_expense - total_maint

    ttk.Label(frame_fin, text=f"Total Income: ₹{total_income:.2f}", font=("Helvetica", 14, "bold")).pack(pady=10)
    ttk.Label(frame_fin, text=f"Total Expenses: ₹{total_expense:.2f}", font=("Helvetica", 14, "bold")).pack(pady=10)
    ttk.Label(frame_fin, text=f"Total Maintenance: ₹{total_maint:.2f}", font=("Helvetica", 14, "bold")).pack(pady=10)
    ttk.Label(frame_fin, text=f"Net Profit: ₹{net_profit:.2f}", font=("Helvetica", 16, "bold"), foreground="darkgreen").pack(pady=20)
