import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import bcrypt
from app.gui.base_window import BaseWindow
from app.gui.dashboard import open_dashboard


def verify_password(plain_password: str, stored_hash: str) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), stored_hash.encode("utf-8"))


class LoginWindow(BaseWindow):
    def __init__(self, parent):
        super().__init__(parent, title="Physiotherapy Clinic - Login")

        # Close program when login window is closed
        self.protocol("WM_DELETE_WINDOW", self.on_close)

        frame = self.get_content_frame()
        frame.configure(style="TFrame")

        for i in range(3):
            frame.columnconfigure(i, weight=1)
            frame.rowconfigure(i, weight=1)

        card = ttk.Frame(frame, padding=40, style="TFrame")
        card.grid(row=1, column=1, sticky="nsew")

        title_label = ttk.Label(
            card,
            text="Welcome to Physiotherapy Clinic Management System",
            font=("Helvetica", 18, "bold"),
            anchor="center",
            background="white"
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 40))

        ttk.Label(card, text="Email:", font=("Helvetica", 13, "bold")).grid(row=1, column=0, sticky="e", pady=10, padx=5)
        self.email_entry = ttk.Entry(card, width=35)
        self.email_entry.grid(row=1, column=1, pady=10, padx=5)

        ttk.Label(card, text="Password:", font=("Helvetica", 13, "bold")).grid(row=2, column=0, sticky="e", pady=10, padx=5)
        self.password_entry = ttk.Entry(card, width=35, show="*")
        self.password_entry.grid(row=2, column=1, pady=10, padx=5)

        self.login_button = ttk.Button(card, text="Login", command=self.login)
        self.login_button.grid(row=3, column=0, columnspan=2, pady=30)

        card.columnconfigure(0, weight=1)
        card.columnconfigure(1, weight=1)

    def login(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()

        if not email or not password:
            messagebox.showerror("Input Error", "Please enter both email and password.")
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="rtc@123",
                database="physiotherapy_clinic"
            )
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM employee WHERE email=%s", (email,))
            user = cursor.fetchone()
            conn.close()

            if user and verify_password(password, user["password_hash"]):
                messagebox.showinfo("Login Success", f"Welcome, {user['full_name']}!")
                self.destroy()
                # Open dashboard attached to the same root
                open_dashboard(self.master, user["role"], user["full_name"])
            else:
                messagebox.showerror("Login Failed", "Invalid email or password.")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error connecting to database:\n{err}")

    def on_close(self):
        """Ensure the program terminates when the login window is closed."""
        self.destroy()
        # Quit the single app mainloop (on the root)
        if self.master:
            self.master.quit()


def open_login_window(root):
    """Entry point for the full-screen login window."""
    LoginWindow(root)
