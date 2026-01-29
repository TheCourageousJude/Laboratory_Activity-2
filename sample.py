import tkinter as tk
from tkinter import messagebox
import os


# The Program's Model
class MiniDatabase:
    def __init__(self, username, password):
        self.username = username
        self.filename = f"database_{username}.txt"
        self.__password = password

    def register(self):
        if os.path.exists(self.filename):
            raise FileExistsError("Account already exists.")

        with open(self.filename, "w") as f:
            f.write(self.__password + "\n")

    def authenticate(self, input_password):
        if not os.path.exists(self.filename):
            raise FileNotFoundError("Account does not exist.")

        with open(self.filename, "r") as f:
            stored_password = f.readline().strip()

        if stored_password != input_password:
            raise PermissionError("Incorrect password.")

    def read_content(self):
        with open(self.filename, "r") as f:
            lines = f.readlines()[1:]  # skip password
        return "".join(lines)

    def save_content(self, text):
        with open(self.filename, "r") as f:
            password = f.readline()

        with open(self.filename, "w") as f:
            f.write(password)
            f.write(text)


# Global State
current_db = None


# GUI Helpers (for TKinter)
def clear_frame():
    for widget in root.winfo_children():
        widget.destroy()


# Screens of the entire program
def show_main_menu():
    clear_frame()

    # Center frame
    frame = tk.Frame(root)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    # ASCII block font
    banner_text = """\
█   █ ███ █  █ ███     ██   █  ███  █  ██   █   ██ ███ 
██ ██  █  ██ █  █      █ █ ███  █  ███ █ █ ███ █   █   
█ █ █  █  █ ██  █      █ █ █ █  █  █ █ ██  █ █ █   ██  
█   █  █  █ ██  █      █ █ ███  █  ███ ██  ███  █  █   
█   █  █  █  █  █      █ █ █ █  █  █ █ █ █ █ █   █ █   
█   █ ███ █  █ ███     ██  █ █  █  █ █ ██  █ █ ██  ███ 
                                                 
"""
    tk.Label(
        frame,
        text=banner_text,
        font=("Courier", 10, "bold"),  # Monospaced
        fg="#1a73e8",
        justify="center"
    ).pack(pady=20)

    # Enlarged and colored Register button
    tk.Button(
        frame,
        text="Register Account",
        width=25,
        height=2,
        font=("Arial", 14, "bold"),
        bg="#34a853",
        fg="white",
        command=show_register
    ).pack(pady=15)

    # Enlarged and colored Login button
    tk.Button(
        frame,
        text="Login Account",
        width=25,
        height=2,
        font=("Arial", 14, "bold"),
        bg="#4285f4",
        fg="white",
        command=show_login
    ).pack(pady=15)


def show_register():
    clear_frame()

    frame = tk.Frame(root)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame, text="Register New Account", font=("Arial", 14)).pack(pady=10)

    tk.Label(frame, text="Username").pack()
    username_entry = tk.Entry(frame)
    username_entry.pack()

    tk.Label(frame, text="Password").pack()
    password_entry = tk.Entry(frame, show="*")
    password_entry.pack()

    show_password_var = tk.IntVar()

    def toggle_password():
        if show_password_var.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")

    tk.Checkbutton(frame, text="Show Password", variable=show_password_var, command=toggle_password).pack(pady=5)

    def register():
        try:
            db = MiniDatabase(username_entry.get(), password_entry.get())
            db.register()
            messagebox.showinfo("Success", "Account registered successfully.")
            show_main_menu()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(frame, text="Register", width=20, command=register).pack(pady=10)
    tk.Button(frame, text="Back", width=20, command=show_main_menu).pack()


def show_login():
    clear_frame()

    frame = tk.Frame(root)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame, text="Login Account", font=("Arial", 14)).pack(pady=10)

    tk.Label(frame, text="Username").pack()
    username_entry = tk.Entry(frame)
    username_entry.pack()

    tk.Label(frame, text="Password").pack()
    password_entry = tk.Entry(frame, show="*")
    password_entry.pack()

    show_password_var = tk.IntVar()

    def toggle_password():
        if show_password_var.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")

    tk.Checkbutton(frame, text="Show Password", variable=show_password_var, command=toggle_password).pack(pady=5)

    def login():
        global current_db
        try:
            db = MiniDatabase(username_entry.get(), password_entry.get())
            db.authenticate(password_entry.get())
            current_db = db
            show_db_editor()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(frame, text="Login", width=20, command=login).pack(pady=10)
    tk.Button(frame, text="Back", width=20, command=show_main_menu).pack()


def show_db_editor():
    clear_frame()

    tk.Label(root, text=f"DATABASE ACTIVE: {current_db.username}", font=("Arial", 14), fg="green").pack(pady=5)

    text_area = tk.Text(root, width=55, height=25)
    text_area.pack(pady=10)

    text_area.insert("1.0", current_db.read_content())

    def save():
        current_db.save_content(text_area.get("1.0", "end-1c"))
        messagebox.showinfo("Saved", "Content saved.")

    tk.Button(root, text="Save Changes", width=20, command=save).pack(pady=5)
    tk.Button(root, text="Logout", width=20, command=show_main_menu).pack(pady=5)


# Root window
root = tk.Tk()
root.title("Mini-Database")
root.geometry("500x600")
root.resizable(False, False)

show_main_menu()
root.mainloop()