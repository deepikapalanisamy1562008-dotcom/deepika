import tkinter as tk
from tkinter import messagebox

def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "deepika" and password == "1234":
        root.destroy()  # Login page close
        welcome_page()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password!")

def welcome_page():
    welcome = tk.Tk()
    welcome.title("Welcome Page")
    welcome.geometry("500x300")
    welcome.resizable(False, False)

    tk.Label(
        welcome,
        text="Welcome!\nLogin Successful",
        font=("Arial", 24, "bold"),
        fg="green"
    ).place(relx=0.5, rely=0.5, anchor="center")

    welcome.mainloop()

root = tk.Tk()
root.title("Login Page")
root.geometry("350x250")
root.resizable(False, False)

tk.Label(root, text="LOGIN", font=("Arial", 18, "bold")).pack(pady=20)

tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root, width=30)
username_entry.pack(pady=5)

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, width=30, show="*")
password_entry.pack(pady=5)

tk.Button(
    root,
    text="Login",
    width=15,
    command=login,
    bg="#4CAF50",
    fg="white"
).pack(pady=20)

root.mainloop()
