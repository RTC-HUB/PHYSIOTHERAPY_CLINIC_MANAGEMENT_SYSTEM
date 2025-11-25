from tkinter import ttk

def set_styles():
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TButton", font=("Arial", 12), padding=6)
    style.configure("TLabel", font=("Arial", 12))
    style.configure("Header.TLabel", font=("Arial", 16, "bold"))
    style.configure("TEntry", font=("Arial", 12))
