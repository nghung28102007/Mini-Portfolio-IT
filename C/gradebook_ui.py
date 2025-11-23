import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Gradebook UI")
root.geometry("400x300")

label = tk.Label(root, text="Student Gradebook", font=("Arial", 16, "bold"))
label.pack(pady=20)

columns = ("code", "course", "score")
table = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col.capitalize())
    table.column(col, anchor="center", width=100)

table.pack(expand=True, fill="both", padx=20, pady=20)


sample_data = [
    ("COM101", "Intro to Programming", "A"),
    ("MAT202", "Calculus II", "B+"),
    ("ENG150", "English Writing", "A-"),
]


for row in sample_data:
    table.insert("", tk.END, values=row)

frame = tk.Frame(root)
frame.pack(pady=10)

btn_add = tk.Button(frame, text="Add Course", width=12)
btn_add.grid(row=0, column=0, padx=5)

btn_update = tk.Button(frame, text="Update Course", width=12)
btn_update.grid(row=0, column=1, padx=5)

btn_delete = tk.Button(frame, text="Delete Course", width=12)
btn_delete.grid(row=0, column=2, padx=5)


def add_course():
    form = tk.Toplevel(root)
    form.title("Add Course")
    form.geometry("300x250")

    tk.Label(form, text="Course Code:").pack()
    entry_code = tk.Entry(form)
    entry_code.pack()

    tk.Label(form, text="Course Name:").pack()
    entry_name = tk.Entry(form)
    entry_name.pack()

    tk.Label(form, text="Score:").pack()
    entry_score = tk.Entry(form)
    entry_score.pack()

    def save_course():
        code = entry_code.get()
        name = entry_name.get()
        score = entry_score.get()

        if code and name and score:
            table.insert("", tk.END, values=(code, name, score))
            form.destroy()
        else:
            messagebox.showwarning("Input Error", "All fields are required.")

    tk.Button(form, text="Save", command=save_course).pack(pady=10)


def update_course():
    selected_item = table.selection()
    if not selected_item:
        messagebox.showwarning("Selection Error", "No course selected.")
        return

    current_values = table.item(selected_item[0])["values"]

    form = tk.Toplevel(root)
    form.title("Update Course")
    form.geometry("300x250")

    tk.Label(form, text="Course Code:").pack()
    entry_code = tk.Entry(form)
    entry_code.pack()
    entry_code.insert(0, current_values[0])

    tk.Label(form, text="Course Name:").pack()
    entry_name = tk.Entry(form)
    entry_name.pack()
    entry_name.insert(0, current_values[1])

    tk.Label(form, text="Score:").pack()
    entry_score = tk.Entry(form)
    entry_score.pack()
    entry_score.insert(0, current_values[2])

    def save_updates():
        code = entry_code.get()
        name = entry_name.get()
        score = entry_score.get()

        if code and name and score:
            table.item(selected_item[0], values=(code, name, score))
            form.destroy()
        else:
            messagebox.showwarning("Input Error", "All fields are required.")

    tk.Button(form, text="Save", command=save_updates).pack(pady=10)



def delete_course():
    selected_item = table.selection()
    if not selected_item:
        messagebox.showwarning("Selection Error", "No course selected.")
        return

    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected course?")
    if confirm:
        table.delete(selected_item[0])



btn_add.config(command=add_course)
btn_update.config(command=update_course)
btn_delete.config(command=delete_course)

root.mainloop()
