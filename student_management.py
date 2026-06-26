from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector

# ================= DATABASE =================

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="student_management"
    )

# ================= LOGIN WINDOW =================

def login():

    username = user_entry.get()
    password = pass_entry.get()

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = "SELECT * FROM admin WHERE username=%s AND password=%s"
        cursor.execute(query, (username, password))

        row = cursor.fetchone()

        conn.close()

        if row:
            login_window.destroy()
            open_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Username or Password")

    except Exception as e:
        messagebox.showerror("Database Error", str(e))


# ================= DASHBOARD =================

def open_dashboard():

    root = Tk()
    root.title("Student Management System")
    root.geometry("1100x650")
    root.configure(bg="white")

    # Variables
    name_var = StringVar()
    age_var = StringVar()
    gender_var = StringVar()
    course_var = StringVar()
    email_var = StringVar()
    phone_var = StringVar()

    selected_id = StringVar()

    # ================= FUNCTIONS =================

    def clear_fields():
        selected_id.set("")
        name_var.set("")
        age_var.set("")
        gender_var.set("")
        course_var.set("")
        email_var.set("")
        phone_var.set("")

    def fetch_students():

        for row in student_table.get_children():
            student_table.delete(row)

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students")

        rows = cursor.fetchall()

        for row in rows:
            student_table.insert("", END, values=row)

        conn.close()

    def add_student():

        if name_var.get() == "":
            messagebox.showerror("Error", "Name Required")
            return

        conn = connect_db()
        cursor = conn.cursor()

        query = """
        INSERT INTO students
        (name,age,gender,course,email,phone)
        VALUES(%s,%s,%s,%s,%s,%s)
        """

        values = (
            name_var.get(),
            age_var.get(),
            gender_var.get(),
            course_var.get(),
            email_var.get(),
            phone_var.get()
        )

        cursor.execute(query, values)
        conn.commit()
        conn.close()

        fetch_students()
        clear_fields()

        messagebox.showinfo("Success", "Student Added Successfully")

    def update_student():

        if selected_id.get() == "":
            messagebox.showerror("Error", "Select Student First")
            return

        conn = connect_db()
        cursor = conn.cursor()

        query = """
        UPDATE students
        SET name=%s,
            age=%s,
            gender=%s,
            course=%s,
            email=%s,
            phone=%s
        WHERE id=%s
        """

        values = (
            name_var.get(),
            age_var.get(),
            gender_var.get(),
            course_var.get(),
            email_var.get(),
            phone_var.get(),
            selected_id.get()
        )

        cursor.execute(query, values)
        conn.commit()
        conn.close()

        fetch_students()
        clear_fields()

        messagebox.showinfo("Success", "Record Updated")

    def delete_student():

        if selected_id.get() == "":
            messagebox.showerror("Error", "Select Student First")
            return

        answer = messagebox.askyesno(
            "Confirm",
            "Delete Selected Student?"
        )

        if answer:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM students WHERE id=%s",
                (selected_id.get(),)
            )

            conn.commit()
            conn.close()

            fetch_students()
            clear_fields()

            messagebox.showinfo("Success", "Student Deleted")

    def get_data(event):

        selected = student_table.focus()

        data = student_table.item(selected)

        row = data["values"]

        if row:

            selected_id.set(row[0])
            name_var.set(row[1])
            age_var.set(row[2])
            gender_var.set(row[3])
            course_var.set(row[4])
            email_var.set(row[5])
            phone_var.set(row[6])

    # ================= TITLE =================

    Label(
        root,
        text="Student Management System",
        font=("Arial", 22, "bold"),
        bg="navy",
        fg="white"
    ).pack(fill=X)

    # ================= FORM =================

    frame = Frame(root)
    frame.pack(fill=X, padx=10, pady=10)

    Label(frame, text="Name").grid(row=0, column=0, padx=5, pady=5)
    Entry(frame, textvariable=name_var, width=25).grid(row=0, column=1)

    Label(frame, text="Age").grid(row=0, column=2)
    Entry(frame, textvariable=age_var, width=25).grid(row=0, column=3)

    Label(frame, text="Gender").grid(row=1, column=0)

    gender_combo = ttk.Combobox(
        frame,
        textvariable=gender_var,
        values=["Male", "Female", "Other"],
        width=22
    )
    gender_combo.grid(row=1, column=1)

    Label(frame, text="Course").grid(row=1, column=2)
    Entry(frame, textvariable=course_var, width=25).grid(row=1, column=3)

    Label(frame, text="Email").grid(row=2, column=0)
    Entry(frame, textvariable=email_var, width=25).grid(row=2, column=1)

    Label(frame, text="Phone").grid(row=2, column=2)
    Entry(frame, textvariable=phone_var, width=25).grid(row=2, column=3)

    # ================= BUTTONS =================

    btn_frame = Frame(root)
    btn_frame.pack(pady=10)

    Button(
        btn_frame,
        text="Add",
        bg="green",
        fg="white",
        width=15,
        command=add_student
    ).grid(row=0, column=0, padx=5)

    Button(
        btn_frame,
        text="Update",
        bg="blue",
        fg="white",
        width=15,
        command=update_student
    ).grid(row=0, column=1, padx=5)

    Button(
        btn_frame,
        text="Delete",
        bg="red",
        fg="white",
        width=15,
        command=delete_student
    ).grid(row=0, column=2, padx=5)

    Button(
        btn_frame,
        text="Clear",
        width=15,
        command=clear_fields
    ).grid(row=0, column=3, padx=5)

    # ================= TABLE =================

    table_frame = Frame(root)
    table_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

    cols = (
        "ID",
        "Name",
        "Age",
        "Gender",
        "Course",
        "Email",
        "Phone"
    )

    student_table = ttk.Treeview(
        table_frame,
        columns=cols,
        show="headings"
    )

    for col in cols:
        student_table.heading(col, text=col)
        student_table.column(col, width=150)

    student_table.pack(fill=BOTH, expand=True)

    student_table.bind("<ButtonRelease-1>", get_data)

    fetch_students()

    root.mainloop()

# ================= LOGIN UI =================

login_window = Tk()
login_window.title("Admin Login")
login_window.geometry("400x300")
login_window.resizable(False, False)

Label(
    login_window,
    text="Admin Login",
    font=("Arial", 20, "bold")
).pack(pady=20)

Label(login_window, text="Username").pack()
user_entry = Entry(login_window, width=30)
user_entry.pack(pady=5)

Label(login_window, text="Password").pack()
pass_entry = Entry(login_window, show="*", width=30)
pass_entry.pack(pady=5)

Button(
    login_window,
    text="Login",
    bg="green",
    fg="white",
    width=20,
    command=login
).pack(pady=20)

login_window.mainloop()