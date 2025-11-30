import tkinter as tk
from tkinter import messagebox

tasks = []

def add_task():
    task = entry.get()
    if task:
        tasks.append({"text": task, "done": False})
        entry.delete(0, tk.END)
        update_listbox()

def update_listbox():
    listbox.delete(0, tk.END)
    for t in tasks:
        mark = "✅" if t["done"] else "⬜"
        listbox.insert(tk.END, f"{mark} {t['text']}")

def mark_task():
    selected = listbox.curselection()
    if selected:
        idx = selected[0]
        tasks[idx]["done"] = not tasks[idx]["done"]
        update_listbox()
    else:
        messagebox.showwarning("Warning", "No task selected")

def delete_task():
    selected = listbox.curselection()
    if selected:
        idx = selected[0]
        tasks.pop(idx)
        update_listbox()
    else:
        messagebox.showwarning("Warning", "No task selected")

root = tk.Tk()
root.title("To-Do List")

entry = tk.Entry(root, width=35)
entry.pack()

add_btn = tk.Button(root, text="Add Task", command=add_task)
add_btn.pack()

mark_btn = tk.Button(root, text="Mark", command=mark_task)
mark_btn.pack()

delete_btn = tk.Button(root, text="Delete", command=delete_task)
delete_btn.pack()

listbox = tk.Listbox(root, width=45)
listbox.pack()

root.mainloop()