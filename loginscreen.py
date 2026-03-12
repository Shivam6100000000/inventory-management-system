from tkinter import *
import mysql.connector
from tkinter import messagebox

def login_screen(parent, show_menu, show_create_user):

    frame = Frame(parent, bg="white")
    frame.pack(fill="both", expand=True)

    txtusername = StringVar()
    txtpassword = StringVar()

    def login_clicked():
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()

        u = txtusername.get()
        p = txtpassword.get()

        c.execute("select * from login where username=%s and pasword=%s",(u,p))
        data = c.fetchall()

        if len(data) > 0:
            messagebox.showinfo("THANK YOU","YOU HAVE BEEN LOGGED IN")
            show_menu(frame)
        else:
            messagebox.showinfo("ALERT","USER DOES NOT EXISTS")
            t1.focus()

        clear_clicked()

    def clear_clicked():
        txtusername.set("")
        txtpassword.set("")

    def create_clicked():
        show_create_user(frame)

    l0 = Label(frame,
               text="LOGIN",
               fg="red",
               bg="white",
               font=("High Tower Text",72,"bold","underline"))

    l1 = Label(frame,
               text="USERNAME",
               fg="black",
               bg="white",
               font=("Maiandra GD",20,"italic"))

    l2 = Label(frame,
               text="PASSWORD",
               fg="black",
               bg="white",
               font=("Maiandra GD",20,"italic"))

    l0.place(x=550,y=70)
    l1.place(x=530,y=350)
    l2.place(x=530,y=450)

    t1 = Entry(frame,textvariable=txtusername,font=(15))
    t2 = Entry(frame,show="*",textvariable=txtpassword,font=(15))

    t1.place(x=850,y=355)
    t2.place(x=850,y=455)

    b1 = Button(frame,text="LOGIN",bg="red",fg="white",
                font=("Cascadia Code SemiBold",12,"bold"),
                command=login_clicked)

    b2 = Button(frame,text="CREATE USER",bg="red",fg="white",
                font=("Cascadia Code SemiBold",12,"bold"),
                command=create_clicked)

    b3 = Button(frame,text="CLEAR",bg="red",fg="white",
                font=("Cascadia Code SemiBold",12,"bold"),
                command=clear_clicked)

    b4 = Button(frame,text="EXIT",bg="red",fg="white",
                font=("Cascadia Code SemiBold",12,"bold"),
                command=parent.destroy)

    b1.place(x=585,y=600)
    b2.place(x=695,y=600)
    b3.place(x=850,y=600)
    b4.place(x=960,y=600)

    t1.focus()