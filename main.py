from tkinter import *

# import all screens
from loginscreen import login_screen
from userscreen import user_screen
from menuscreen import menu_screen

from stockentry import stock_entry_screen
from stockupdate import stock_update_screen
from stockissue import stock_issue_screen
from stockrecieve import stock_receive_screen

from allentry import all_entry_report
from allissue import all_issue_report
from allreceive import all_receive_report


root = Tk()
root.title("Inventory Management System")
root.attributes("-fullscreen", True)


# ---------- Screen Switch Function ----------
def change_screen(old_frame, new_screen):
    old_frame.destroy()
    new_screen(root)


# ---------- Wrappers ----------

def show_login(old=None):
    if old:
        old.destroy()
    login_screen(root, show_menu, show_user)


def show_user(old):
    change_screen(old, lambda r: user_screen(r, show_login))


def show_menu(old):
    change_screen(old, lambda r: menu_screen(
        r,
        show_stock_entry,
        show_stock_update,
        show_issue,
        show_receive,
        show_all_entry,
        show_all_issue,
        show_all_receive,
        show_login
    ))


def show_stock_entry(old):
    change_screen(old, lambda r: stock_entry_screen(r, show_menu))


def show_stock_update(old):
    change_screen(old, lambda r: stock_update_screen(r, show_menu))


def show_issue(old):
    change_screen(old, lambda r: stock_issue_screen(r, show_menu))


def show_receive(old):
    change_screen(old, lambda r: stock_receive_screen(r, show_menu))


def show_all_entry(old):
    change_screen(old, lambda r: all_entry_report(r, show_menu))


def show_all_issue(old):
    change_screen(old, lambda r: all_issue_report(r, show_menu))


def show_all_receive(old):
    change_screen(old, lambda r: all_receive_report(r, show_menu))


# start program
show_login()

root.mainloop()