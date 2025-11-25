# base_window.py
import tkinter as tk
from tkinter import ttk

class BaseWindow(tk.Toplevel):
    def __init__(self, parent=None, title="Physiotherapy Clinic Management System"):
        super().__init__(parent)

        # --- Window configuration ---
        self.title(title)
        self.state('zoomed')  # Opens maximized (with title bar)
        self.resizable(True, True)
        self.configure(bg="#f2f4f8")  # Light gray background

        # --- Styling ---
        self.style = ttk.Style(self)
        self.style.theme_use("clam")  # Modern ttk theme
        self._configure_styles()

        # --- Layout: Main structure ---
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        # Header (soft blue)
        self.header_frame = tk.Frame(self, bg="#cce0ff", height=80)
        self.header_frame.grid(row=0, column=0, sticky="ew")
        self.header_frame.grid_propagate(False)

        # Title label inside header
        self.title_label = ttk.Label(
            self.header_frame,
            text=title,
            background="#cce0ff",
            font=("Helvetica", 20, "bold"),
            anchor="center"
        )
        self.title_label.pack(fill="both", expand=True)

        # Main frame (white content area)
        self.main_frame = ttk.Frame(self, padding=30)
        self.main_frame.grid(row=1, column=0, sticky="nsew")

        # Make main content area responsive
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.rowconfigure(0, weight=1)

    def _configure_styles(self):
        """Configure a modern ttk style for buttons, labels, and frames."""
        self.style.configure(
            "TFrame",
            background="white"
        )

        self.style.configure(
            "TLabel",
            background="white",
            font=("Helvetica", 12)
        )

        # Standard button style
        self.style.configure(
            "TButton",
            background="#5fa8f5",
            foreground="white",
            font=("Helvetica", 11, "bold"),
            padding=8,
            borderwidth=0,
            relief="flat"
        )
        self.style.map(
            "TButton",
            background=[("active", "#4d94e0"), ("pressed", "#3b82d6")]
        )

    def get_content_frame(self):
        """Return the main content frame (white panel) for child GUIs."""
        return self.main_frame

    def add_section(self, title_text):
        """Add a section header inside the main content area."""
        label = ttk.Label(
            self.main_frame,
            text=title_text,
            font=("Helvetica", 16, "bold"),
            background="white",
            anchor="w"
        )
        label.grid(row=0, column=0, columnspan=2, pady=(0, 20), sticky="w")
        return label
