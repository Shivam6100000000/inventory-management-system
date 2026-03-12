from tkinter import *
from tkinter import messagebox
import mysql.connector


def user_screen(parent, show_login):

    frame = Frame(parent)
    frame.pack(fill="both", expand=True)

    txtusername = StringVar()
    txtpassword = StringVar()

    def created_clicked():

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()

        u = txtusername.get()
        p = txtpassword.get()

        if u == "":
            messagebox.showinfo("Error", "Please enter username")
            t1.focus()

        elif p == "":
            messagebox.showinfo("Error", "Please enter password")
            t2.focus()

        else:

            c.execute("select * from login where username=%s", (u,))
            datalist = c.fetchall()

            if len(datalist) > 0:
                messagebox.showinfo("Error", "Username already exists")
                t1.focus()

            else:
                c.execute(
                    "insert into login(username,pasword) values (%s,%s)",
                    (u, p)
                )

                con.commit()

                messagebox.showinfo("Success", "User created successfully")

                clear_clicked()

        con.close()

    def clear_clicked():

        txtusername.set("")
        txtpassword.set("")

    def exit_clicked():
        show_login(frame)

    l0 = Label(frame, text="Create New User",
               fg="black",
               font=("Arial", 40, "bold"))

    l1 = Label(frame,
               text="Username --",
               font=("Arial", 20, "bold"))

    l2 = Label(frame,
               text="Password --",
               font=("Arial", 20, "bold"))

    l0.place(x=400, y=80)
    l1.place(x=500, y=350)
    l2.place(x=500, y=450)

    t1 = Entry(frame,
               textvariable=txtusername,
               font=("Arial", 15))

    t2 = Entry(frame,
               textvariable=txtpassword,
               show="*",
               font=("Arial", 15))

    t1.place(x=800, y=355)
    t2.place(x=800, y=455)

    b1 = Button(frame,
                text="Create User",
                command=created_clicked,
                fg="white",
                bg="green",
                font=("Arial", 20, "bold"))

    b2 = Button(frame,
                text="Clear",
                command=clear_clicked,
                fg="white",
                bg="green",
                font=("Arial", 20, "bold"))

    b3 = Button(frame,
                text="Exit",
                command=exit_clicked,
                fg="white",
                bg="green",
                font=("Arial", 20, "bold"))

    b1.place(x=550, y=600)
    b2.place(x=750, y=600)
    b3.place(x=870, y=600)

    t1.focus()