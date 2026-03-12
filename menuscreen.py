from tkinter import *

def menu_screen(parent,
                show_stock_entry,
                show_stock_update,
                show_issue,
                show_receive,
                show_all_entry,
                show_all_issue,
                show_all_receive,
                show_login):

    frame = Frame(parent, bg="#2c3e50")
    frame.pack(fill="both", expand=True)

    # ---------- Title ----------
    l0 = Label(
        frame,
        text="WELCOME\nTO\nGENERAL\nDEPARTMENTAL\nSTORE",
        fg="white",
        bg="#2c3e50",
        font=("Monotype Corsiva", 60, "bold")
    )

    l0.place(relx=0.5, rely=0.3, anchor="center")

    # ---------- Menu ----------
    mymenu = Menu(parent)
    parent.config(menu=mymenu)

    stockmenu = Menu(mymenu, tearoff=0)
    transactionmenu = Menu(mymenu, tearoff=0)
    reportmenu = Menu(mymenu, tearoff=0)
    exitmenu = Menu(mymenu, tearoff=0)

    mymenu.add_cascade(label="STOCK", menu=stockmenu)
    mymenu.add_cascade(label="TRANSACTION", menu=transactionmenu)
    mymenu.add_cascade(label="REPORT", menu=reportmenu)
    mymenu.add_cascade(label="EXIT", menu=exitmenu)

    # ---------- STOCK ----------
    stockmenu.add_command(
        label="ADD ITEM",
        command=lambda: show_stock_entry(frame)
    )

    stockmenu.add_separator()

    stockmenu.add_command(
        label="UPDATE ITEM",
        command=lambda: show_stock_update(frame)
    )

    # ---------- TRANSACTION ----------
    transactionmenu.add_command(
        label="ITEM ISSUE",
        command=lambda: show_issue(frame)
    )

    transactionmenu.add_separator()

    transactionmenu.add_command(
        label="ITEM RECEIVE",
        command=lambda: show_receive(frame)
    )

    # ---------- REPORT ----------
    reportmenu.add_command(
        label="ALL ITEMS DETAILS",
        command=lambda: show_all_entry(frame)
    )

    reportmenu.add_separator()

    reportmenu.add_command(
        label="ALL ITEMS ISSUE",
        command=lambda: show_all_issue(frame)
    )

    reportmenu.add_separator()

    reportmenu.add_command(
        label="ALL ITEM RECEIVE",
        command=lambda: show_all_receive(frame)
    )

    # ---------- EXIT ----------
    exitmenu.add_command(
        label="LOGOUT",
        command=lambda: show_login(frame)
    )