from tkinter.ttk import *
from tkinter import *
from tkinter import messagebox
import mysql.connector
from datetime import datetime


def stock_issue_screen(parent, show_menu):

    frame = Frame(parent)
    frame.pack(fill="both", expand=True)

    txticode = StringVar()
    txtiname = StringVar()
    txtrate = StringVar()
    txtqoh = StringVar()
    txtdoi = StringVar()
    txtqty = StringVar()

    def geticodes():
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
            l = []
            for row in datalist:
                l.append(row[0])
            t1['values'] = l

        con.close()

    def showdetails(event):

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()
        ic = txticode.get()

        c.execute("select * from stock where icode=%s", (ic,))
        datalist = c.fetchall()

        for row in datalist:
            txtiname.set(row[1])
            txtrate.set(str(row[2]))
            txtqoh.set(str(row[3]))

            d = datetime.now()
            txtdoi.set(d.strftime("%d-%m-%Y %H:%M:%S"))

        con.close()

    def issue_clicked():

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()

        ic = txticode.get()
        q = int(txtqoh.get())
        doi = txtdoi.get()
        qtyissued = int(txtqty.get())

        if qtyissued > 0 and qtyissued <= q:

            new_qoh = q - qtyissued

            c.execute(
                "update stock set qoh=%s where icode=%s",
                (new_qoh, ic)
            )

            con.commit()

            c.execute(
                "insert into issue(icode,doi,qtyissued) values (%s,%s,%s)",
                (ic, doi, qtyissued)
            )

            con.commit()

            messagebox.showinfo("Great!", "1 Item issued")

            clear_clicked()
            geticodes()
            t1.focus()

        con.close()

    def clear_clicked():

        txticode.set("")
        txtiname.set("")
        txtrate.set("")
        txtqoh.set("")
        txtqty.set("")
        txtdoi.set("")

    def exit_clicked():
        show_menu(frame)

    l0 = Label(frame, text="Stock Issue Screen")

    l1 = Label(frame, text="Enter Item Code")
    l2 = Label(frame, text="Enter Item Name")
    l3 = Label(frame, text="Enter Rate")
    l4 = Label(frame, text="Enter Quantity")
    l5 = Label(frame, text="Enter Date of Issue")
    l6 = Label(frame, text="Enter Quantity Issued")

    t1 = Combobox(frame, textvariable=txticode)
    t1.bind("<<ComboboxSelected>>", showdetails)

    t2 = Entry(frame, textvariable=txtiname)
    t3 = Entry(frame, textvariable=txtrate)
    t4 = Entry(frame, textvariable=txtqoh)
    t5 = Entry(frame, textvariable=txtdoi)
    t6 = Entry(frame, textvariable=txtqty)

    b1 = Button(frame, text="Issue", command=issue_clicked)
    b2 = Button(frame, text="Clear", command=clear_clicked)
    b3 = Button(frame, text="Exit", command=exit_clicked)

    l0.place(x=200, y=50)

    l1.place(x=150, y=100)
    l2.place(x=150, y=150)
    l3.place(x=150, y=200)
    l4.place(x=150, y=250)
    l5.place(x=150, y=300)
    l6.place(x=150, y=350)

    t1.place(x=280, y=100)
    t2.place(x=280, y=150)
    t3.place(x=280, y=200)
    t4.place(x=280, y=250)
    t5.place(x=280, y=300)
    t6.place(x=280, y=350)

    b1.place(x=200, y=500)
    b2.place(x=300, y=500)
    b3.place(x=400, y=500)

    geticodes()
    t1.focus()