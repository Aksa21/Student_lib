import tkinter as tk
from tkinter import messagebox

from backend import (
    add_student,
    view_students,
    search_student,
    update_marks,
    delete_student
)

# Main Window
root = tk.Tk()

root.title("Student Record Manager")
root.geometry("500x500")


# Functions
def add_data():

    student_id = entry_id.get()
    name = entry_name.get()
    marks = entry_marks.get()

    add_student(student_id, name, marks)

    messagebox.showinfo("Success", "Student Added")


def show_students():

    output_box.delete(1.0, tk.END)

    data = view_students()

    output_box.insert(tk.END, data)


def search_data():

    student_id = entry_id.get()

    result = search_student(student_id)

    output_box.delete(1.0, tk.END)

    output_box.insert(tk.END, result)


def update_data():

    student_id = entry_id.get()
    marks = entry_marks.get()

    result = update_marks(student_id, marks)

    messagebox.showinfo("Update", result)


def delete_data():

    student_id = entry_id.get()

    result = delete_student(student_id)

    messagebox.showinfo("Delete", result)


# Labels and Entries
title = tk.Label(root, text="Student Record Manager", font=("Arial", 18))
title.pack(pady=10)


label_id = tk.Label(root, text="Student ID")
label_id.pack()

entry_id = tk.Entry(root, width=30)
entry_id.pack()


label_name = tk.Label(root, text="Student Name")
label_name.pack()

entry_name = tk.Entry(root, width=30)
entry_name.pack()


label_marks = tk.Label(root, text="Marks")
label_marks.pack()

entry_marks = tk.Entry(root, width=30)
entry_marks.pack()


# Buttons
btn_add = tk.Button(root, text="Add Student", command=add_data)
btn_add.pack(pady=5)

btn_view = tk.Button(root, text="View Students", command=show_students)
btn_view.pack(pady=5)

btn_search = tk.Button(root, text="Search Student", command=search_data)
btn_search.pack(pady=5)

btn_update = tk.Button(root, text="Update Marks", command=update_data)
btn_update.pack(pady=5)

btn_delete = tk.Button(root, text="Delete Student", command=delete_data)
btn_delete.pack(pady=5)


# Output Box
output_box = tk.Text(root, width=50, height=10)
output_box.pack(pady=10)


# Run GUI
root.mainloop()