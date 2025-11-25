from app.gui.login_window import open_login_window
import tkinter as tk

if __name__ == "__main__":
    # Create a single root for the whole application and keep it hidden.
    root = tk.Tk()
    root.withdraw()

    # Open the login window as a Toplevel attached to this root.
    open_login_window(root)

    # Run a single mainloop for the entire app, then clean up.
    root.mainloop()
    root.destroy()
