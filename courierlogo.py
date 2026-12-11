
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

root = tk.Tk()
root.title("Courier Activity Log")
root.geometry("1000x700")
root.configure(bg="#eaf2ff")

# Header
header = tk.Frame(root, bg="#073763", height=100)
header.pack(fill="x")

logo = tk.Label(
    header,
    text="🚚 📦",
    font=("Arial", 35),
    bg="#073763",
    fg="white"
)
logo.pack(side="left", padx=20)

tk.Label(
    header,
    text="COURIER ACTIVITY LOG\nTrack • Manage • Deliver",
    font=("Arial", 23, "bold"),
    bg="#073763",
    fg="white"
).pack(side="left", padx=15)

# Delivery logo section
tk.Label(
    root,
    text="📦  FAST • SAFE • ON TIME  📍",
    font=("Arial", 20, "bold"),
    bg="#eaf2ff",
    fg="#073763"
).pack(pady=15)

# Input form
form = tk.Frame(root, bg="#eaf2ff")
form.pack(pady=10)

labels = ["Courier ID", "Customer Name", "Destination"]
entries = []

for i, label in enumerate(labels):
    tk.Label(form, text=label + ":", font=("Arial", 12, "bold"),
             bg="#eaf2ff").grid(row=i, column=0, padx=15, pady=8)

    entry = tk.Entry(form, font=("Arial", 12), width=30)
    entry.grid(row=i, column=1, pady=8)
    entries.append(entry)

tk.Label(form, text="Courier Status:", font=("Arial", 12, "bold"),
         bg="#eaf2ff").grid(row=3, column=0, padx=15, pady=8)

status = ttk.Combobox(
    form,
    values=["Booked", "Dispatched", "In Transit",
            "Out for Delivery", "Delivered"],
    state="readonly",
    width=28
)
status.grid(row=3, column=1, pady=8)
status.set("Booked")

# Activity table
columns = ("ID", "Customer Name", "Destination",
           "Status", "Date & Time")

table = ttk.Treeview(root, columns=columns,
                     show="headings", height=12)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=180, anchor="center")

table.pack(fill="x", padx=20, pady=20)

def add_activity():
    data = [entry.get().strip() for entry in entries]

    if not all(data):
        messagebox.showwarning("Warning", "Fill all details")
        return

    record = data + [
        status.get(),
        datetime.now().strftime("%d-%m-%Y %I:%M %p")
    ]

    table.insert("", "end", values=record)

    for entry in entries:
        entry.delete(0, tk.END)

    status.set("Booked")
    messagebox.showinfo("Success", "Delivery activity added!")

def clear_records():
    for item in table.get_children():
        table.delete(item)

def search_record():
    search_id = entries[0].get().strip()

    if not search_id:
        messagebox.showwarning("Search", "Enter Courier ID")
        return

    for item in table.get_children():
        values = table.item(item)["values"]
        if values[0] == search_id:
            messagebox.showinfo("Courier Found", str(values))
            return

    messagebox.showinfo("Search", "Courier not found")

# Buttons
buttons = tk.Frame(root, bg="#eaf2ff")
buttons.pack(pady=10)

tk.Button(buttons, text="➕ Add Activity",
          command=add_activity, bg="#0866c6",
          fg="white", font=("Arial", 12, "bold"),
          width=16).grid(row=0, column=0, padx=8)

tk.Button(buttons, text="🔄 Clear Records",
          command=clear_records, bg="#7030a0",
          fg="white", font=("Arial", 12, "bold"),
          width=16).grid(row=0, column=1, padx=8)

tk.Button(buttons, text="🔍 Search",
          command=search_record, bg="#198754",
          fg="white", font=("Arial", 12, "bold"),
          width=16).grid(row=0, column=2, padx=8)

tk.Button(buttons, text="Exit",
          command=root.destroy, bg="#073763",
          fg="white", font=("Arial", 12, "bold"),
          width=12).grid(row=0, column=3, padx=8)

tk.Label(
    root,
    text="Your Courier... Our Priority...!",
    font=("Arial", 18, "italic", "bold"),
    bg="#073763",
    fg="white",
    pady=15
).pack(side="bottom", fill="x")

root.mainloop()
