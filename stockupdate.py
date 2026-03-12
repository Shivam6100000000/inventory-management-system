from tkinter.ttk import *
from tkinter import *
from tkinter import messagebox
import mysql.connector


def stock_update_screen(parent, show_menu):

    frame = Frame(parent)
    frame.pack(fill="both", expand=True)

    txticode = StringVar()
    txtiname = StringVar()
    txtrate = StringVar()
    txtqoh = StringVar()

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

        con.close()

    def modify_clicked():

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()

        ic = txticode.get()
        inm = txtiname.get()
        r = txtrate.get()
        q = txtqoh.get()

        c.execute(
            "update stock set iname=%s, irate=%s, qoh=%s where icode=%s",
            (inm, r, q, ic)
        )

        con.commit()

        messagebox.showinfo("Great!", "1 Record Updated")

        con.close()

    def delete_clicked():

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="ichigo"
        )

        c = con.cursor()

        ans = messagebox.askyesno("Alert", "Are you sure?")

        if ans == True:

            ic = txticode.get()

            c.execute("delete from stock where icode=%s", (ic,))
            con.commit()

            messagebox.showinfo("Great!", "1 Record Deleted")

            clear_clicked()
            t1['values'] = []
            geticodes()

        con.close()

    def clear_clicked():

        txticode.set("")
        txtiname.set("")
        txtrate.set("")
        txtqoh.set("")

    def exit_clicked():
        show_menu(frame)

    # Labels
    l0 = Label(frame, text="Stock Updation Screen")

    l1 = Label(frame, text="Enter Item Code")
    l2 = Label(frame, text="Enter Item Name")
    l3 = Label(frame, text="Enter Rate")
    l4 = Label(frame, text="Enter Quantity")

    # Entries
    t1 = Combobox(frame, textvariable=txticode)
    t1.bind("<<ComboboxSelected>>", showdetails)

    t2 = Entry(frame, textvariable=txtiname)
    t3 = Entry(frame, textvariable=txtrate)
    t4 = Entry(frame, textvariable=txtqoh)

    # Buttons
    b0 = Button(frame, text="Modify", command=modify_clicked)
    b1 = Button(frame, text="Delete", command=delete_clicked)
    b2 = Button(frame, text="Clear", command=clear_clicked)
    b3 = Button(frame, text="Exit", command=exit_clicked)

    # Placement
    l0.place(x=200, y=50)

    l1.place(x=150, y=100)
    l2.place(x=150, y=200)
    l3.place(x=150, y=300)
    l4.place(x=150, y=400)

    t1.place(x=280, y=100)
    t2.place(x=280, y=200)
    t3.place(x=280, y=300)
    t4.place(x=280, y=400)

    b0.place(x=200, y=500)
    b1.place(x=300, y=500)
    b2.place(x=400, y=500)
    b3.place(x=500, y=500)

    geticodes()
    t1.focus()