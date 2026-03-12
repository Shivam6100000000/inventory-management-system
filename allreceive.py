from tkinter import *
import mysql.connector

def all_receive_report(parent, show_menu):

    frame = Frame(parent, bg="lavender")
    frame.pack(fill="both", expand=True)

    l0 = Label(frame, text="ALL RECEIVE REPORT",
               fg="green",
               bg="lavender",
               font=("Algerian", 40, "bold"))
    l0.grid(row=0, column=0, columnspan=27)

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="ichigo"
    )

    c = con.cursor()
    c.execute("SELECT * FROM RECEIVE")
    data = c.fetchall()

    j = 1
    for row in data:
        for i in range(len(row)):
            txt = StringVar()
            txt.set(row[i])

            e = Label(frame,
                      textvariable=txt,
                      width=20,
                      bg="white",
                      relief="solid")

            e.grid(row=j, column=i, padx=2, pady=2)

        j += 1

    con.close()

    b1 = Button(frame,
                text="EXIT",
                bg="red",
                fg="white",
                font=("Cascadia Code SemiBold", 20, "bold"),
                command=lambda: show_menu(frame))

    b1.place(x=750, y=600)