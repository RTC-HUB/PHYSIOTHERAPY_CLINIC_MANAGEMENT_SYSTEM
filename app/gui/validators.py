import re
from tkinter import messagebox

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        messagebox.showerror("Validation Error", "Invalid email format")
        return False
    return True

def validate_phone(phone):
    pattern = r'^\+?\d{10,15}$'
    if not re.match(pattern, phone):
        messagebox.showerror("Validation Error", "Invalid phone number")
        return False
    return True

def validate_numeric(value, field_name):
    try:
        float(value)
        return True
    except ValueError:
        messagebox.showerror("Validation Error", f"{field_name} must be numeric")
        return False
