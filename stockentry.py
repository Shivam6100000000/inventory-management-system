from tkinter import *
from tkinter import messagebox
import mysql.connector

def stock_entry_screen(parent, show_menu):

    frame = Frame(parent)
    frame.pack(fill="both", expand=True)

    txticode = StringVar()
    txtiname = StringVar()
    txtrate = StringVar()
    txtqoh = StringVar()

    def geticode():

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()
        c.execute("select icode from stock")
        datalist = c.fetchall()

        if len(datalist) > 0:
            ic = datalist[-1][0] + 1
        else:
            ic = 1001

        txticode.set(str(ic))
        t2.focus()

        con.close()

    def insert_clicked():

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()

        ic = int(txticode.get())
        inm = txtiname.get()
        r = int(txtrate.get())
        q = int(txtqoh.get())

        c.execute(
            "insert into stock(icode,iname,irate,qoh) values (%s,%s,%s,%s)",
            (ic, inm, r, q)
        )

        con.commit()

        messagebox.showinfo("Great!", "1 Item inserted")

        clear_clicked()
        geticode()
        t2.focus()

        con.close()

    def clear_clicked():

        txticode.set("")
        txtiname.set("")
        txtrate.set("")
        txtqoh.set("")

    def exit_clicked():
        show_menu(frame)

    l0 = Label(frame, text="Stock Entry Screen")

    l1 = Label(frame, text="Item Code")
    l2 = Label(frame, text="Item Name")
    l3 = Label(frame, text="Rate")
    l4 = Label(frame, text="QOH")

    t1 = Entry(frame, textvariable=txticode, state="disabled")
    t2 = Entry(frame, textvariable=txtiname)
    t3 = Entry(frame, textvariable=txtrate)
    t4 = Entry(frame, textvariable=txtqoh)

    b1 = Button(frame, text="Insert", command=insert_clicked)
    b2 = Button(frame, text="Clear", command=clear_clicked)
    b3 = Button(frame, text="Exit", command=exit_clicked)

    l0.place(x=200, y=50)

    l1.place(x=150, y=150)
    l2.place(x=150, y=250)
    l3.place(x=150, y=350)
    l4.place(x=150, y=450)

    t1.place(x=350, y=150)
    t2.place(x=350, y=250)
    t3.place(x=350, y=350)
    t4.place(x=350, y=450)

    b1.place(x=200, y=500)
    b2.place(x=300, y=500)
    b3.place(x=400, y=500)

    geticode()