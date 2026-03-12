from tkinter import *
import mysql.connector

def all_issue_report(parent, show_menu):

    frame = Frame(parent, bg="lavender")
    frame.pack(fill="both", expand=True)

    l0 = Label(frame, text="ALL ISSUE REPORT", fg="green",
               bg="lavender", font=("Algerian", 40, "bold"))
    l0.grid(row=0, column=0, columnspan=27)

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="ichigo"
    )

    c = con.cursor()
    c.execute("SELECT * FROM issue")
    data = c.fetchall()

    columns = [desc[0] for desc in c.description]

    # Column Headers
    for i, col in enumerate(columns):
        e = Label(frame,
                  text=col.upper(),
                  bg="lightblue",
                  fg="black",
                  font=("Arial", 12, "bold"),
                  width=20)
        e.grid(row=1, column=i, padx=2, pady=2)

    # Table Data
    j = 2
    for row in data:
        for i in range(len(row)):
            e = Label(frame,
                      text=row[i],
                      width=20,
                      font=("Arial", 10),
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