from tkinter.ttk import *
from tkinter import *
from tkinter import messagebox
import mysql.connector
from datetime import datetime


def stock_receive_screen(parent, show_menu):

    frame = Frame(parent)
    frame.pack(fill="both", expand=True)

    txticode = StringVar()
    txtiname = StringVar()
    txtrate = StringVar()
    txtqoh = StringVar()
    txtdor = StringVar()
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

        txtdor.set(d.strftime("%Y-%m-%d %H:%M:%S"))

        con.close()

    def receive_clicked():

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()

        ic = txticode.get()
        inm = txtiname.get()
        q = int(txtqoh.get())
        dor = txtdor.get()
        qtyreceived = int(txtqty.get())

        if qtyreceived > 0:

            new_qoh = q + qtyreceived

            c.execute(
                "update stock set qoh=%s where icode=%s",
                (new_qoh, ic)
            )

            con.commit()

            c.execute(
                "insert into receive(icode,iname,qtyreceived,dor) values (%s,%s,%s,%s)",
                (ic, inm, qtyreceived, dor)
            )

            con.commit()

            messagebox.showinfo("Success", "1 Item received")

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
        txtdor.set("")

    def exit_clicked():
        show_menu(frame)

    # Labels
    l0 = Label(frame, text="Stock Receive Screen")

    l1 = Label(frame, text="Item Code")
    l2 = Label(frame, text="Item Name")
    l3 = Label(frame, text="Rate")
    l4 = Label(frame, text="Quantity on Hand")
    l5 = Label(frame, text="Date of Receive")
    l6 = Label(frame, text="Enter Quantity Received")

    # Entries
    t1 = Combobox(frame, textvariable=txticode)
    t1.bind("<<ComboboxSelected>>", showdetails)

    t2 = Entry(frame, textvariable=txtiname, state="disabled")
    t3 = Entry(frame, textvariable=txtrate, state="disabled")
    t4 = Entry(frame, textvariable=txtqoh, state="disabled")
    t5 = Entry(frame, textvariable=txtdor, state="disabled")
    t6 = Entry(frame, textvariable=txtqty)

    # Buttons
    b1 = Button(frame, text="Receive", command=receive_clicked)
    b2 = Button(frame, text="Clear", command=clear_clicked)
    b3 = Button(frame, text="Exit", command=exit_clicked)

    # Placement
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