import tkinter as tk
from tkinter import messagebox

total = 0

def add_item():
    global total

    name = name_box.get()
    price_text = price_box.get()
    qty_text = qty_box.get()

    if name == "" or price_text == "" or qty_text == "":
        messagebox.showwarning("Warning", "All fields fill pannu!")
        return

    try:
        price = float(price_text)
        qty = int(qty_text)
    except ValueError:
        messagebox.showerror("Error", "Price and quantity correct-ah enter pannu!")
        return

    item_total = price * qty
    total = total + item_total

    bill_box.insert(tk.END, f"{name}  |  {qty} x {price} = Rs. {item_total}")

    name_box.delete(0, tk.END)
    price_box.delete(0, tk.END)
    qty_box.delete(0, tk.END)

def generate_total():
    if total == 0:
        messagebox.showwarning("Warning", "First item add pannu!")
        return

    total_window = tk.Toplevel(root)
    total_window.title("Final Bill")
    total_window.geometry("400x250")
    total_window.resizable(False, False)

    tk.Label(
        total_window,
        text="BILL GENERATED SUCCESSFULLY!",
        font=("Arial", 16, "bold"),
        fg="green"
    ).pack(pady=35)

    tk.Label(
        total_window,
        text=f"Total Amount: Rs. {total:.2f}",
        font=("Arial", 20, "bold"),
        fg="blue"
    ).pack(pady=15)

    tk.Button(
        total_window,
        text="Close",
        command=total_window.destroy,
        width=15
    ).pack(pady=20)

def clear_all():
    global total

    total = 0
    bill_box.delete(0, tk.END)

root = tk.Tk()
root.title("Billing System")
root.geometry("450x550")
root.resizable(False, False)

tk.Label(root, text="BILLING SYSTEM", font=("Arial", 18, "bold")).pack(pady=15)

tk.Label(root, text="Item Name").pack()
name_box = tk.Entry(root, width=35)
name_box.pack(pady=5)

tk.Label(root, text="Price").pack()
price_box = tk.Entry(root, width=35)
price_box.pack(pady=5)

tk.Label(root, text="Quantity").pack()
qty_box = tk.Entry(root, width=35)
qty_box.pack(pady=5)

tk.Button(
    root,
    text="Add Item",
    command=add_item,
    bg="blue",
    fg="white",
    width=20
).pack(pady=12)

bill_box = tk.Listbox(root, width=55, height=10)
bill_box.pack(pady=10)

tk.Button(
    root,
    text="Generate Total",
    command=generate_total,
    bg="green",
    fg="white",
    width=20
).pack(pady=8)

tk.Button(
    root,
    text="Clear Bill",
    command=clear_all,
    bg="red",
    fg="white",
    width=20
).pack()

root.mainloop()
