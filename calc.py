import tkinter as tk
from tkinter import messagebox

def click(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + str(value))

def calculate():
    try:
        answer = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(answer))
    except:
        messagebox.showerror("Error", "Invalid calculation")

def clear():
    display.delete(0, tk.END)

root = tk.Tk()
root.title("Calculator")
root.geometry("340x420")
root.resizable(False, False)

display = tk.Entry(root, font=("Arial", 20), justify="right")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=15, ipady=10)

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3)
]

for text, row, col in buttons:
    if text == "=":
        tk.Button(
            root, text=text, width=8, height=3,
            command=calculate, bg="green", fg="white"
        ).grid(row=row, column=col, padx=4, pady=4)
    else:
        tk.Button(
            root, text=text, width=8, height=3,
            command=lambda value=text: click(value)
        ).grid(row=row, column=col, padx=4, pady=4)

tk.Button(
    root, text="Clear", width=36, height=2,
    command=clear, bg="red", fg="white"
).grid(row=5, column=0, columnspan=4, pady=10)

root.mainloop()
