import json
import random
import secrets
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
from tkinter.constants import END

from pyperclip import copy

BASE = Path(__file__).parent
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def gen_passwd():

    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    num_letters = random.randint(8, 10)
    num_symbols = random.randint(2, 4)
    num_numbers = random.randint(2, 4)

    password_list = []

    passwd_letters = [secrets.choice(letters) for i in range(num_letters)]
    passwd_symbols = [secrets.choice(symbols) for i in range(num_symbols)]
    passwd_numbers = [secrets.choice(numbers) for i in range(num_numbers)]

    password_list += passwd_letters + passwd_numbers + passwd_symbols
    secrets.SystemRandom().shuffle(password_list)

    password = "".join(password_list)

    passwd_entry.delete(0, END)
    passwd_entry.insert(0, password)
    copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_passwd():
    website = website_entry.get()
    mail = emial_entry.get()
    passwd = passwd_entry.get()

    if 0 in (len(website), len(mail), len(passwd)):
        messagebox.showinfo(title="Empty fields", message="You have left some empty field/fields, please fill it.")
    
    else:
        result = messagebox.askokcancel(title=website, message=f"The email: {mail} and Password: {passwd} for {website}")

        if result:
            try:
                try:
                    with open(f"{BASE}/passwd.json", "r") as f:
                        data = json.load(f)

                except FileNotFoundError:
                    data = {}

                data.setdefault(website, {})[mail] = passwd

                with open(f"{BASE}/passwd.json", "w") as f:
                    json.dump(data, f, indent=4)

            except (OSError, json.JSONDecodeError) as e:
                messagebox.showerror(title="File Error", message=f"Unable to save data: {e}")

            else:
                website_entry.delete(0, END)
                passwd_entry.delete(0, END)

# ---------------------------- SEARCHING PASSWORD ------------------------------- #

def search_passwd():
    try:
        with open(f"{BASE}/passwd.json", "r") as f:
            data = json.load(f)

    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="Error, Data file Not Found")

    except:
        messagebox.showinfo(title="Error", message="Error, Data Not Found")

    else:
        name = website_entry.get()
        mail = emial_entry.get()

        datum = data.get(name)

        if mail in datum:
            messagebox.showinfo(title="Search Results", message=f"The password for {name} under {mail} is {datum[mail]}")
        else:
            messagebox.showinfo(title="Search Results", message="No matching entry found")


# ---------------------------- UI SETUP ------------------------------- #
window = tk.Tk()
window.title("My Password manager")
window.config(padx=20, pady=20)

canvas = tk.Canvas(window, width=200, height=200)
img = tk.PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=img)
canvas.grid(row=1, column=2)


label1 = tk.Label(text="Website:", pady=10)
label1.grid(row=2, column=1)

label2 = tk.Label(text="Email / Username:", pady=10)
label2.grid(row=3, column=1)

label3 = tk.Label(text="Password:", pady=10)
label3.grid(row=4, column=1)

website_entry = tk.Entry(width=21)
website_entry.focus()
website_entry.grid(row=2, column=2)

emial_entry = tk.Entry(width=42)
emial_entry.grid(row=3, column=2, columnspan=2)

passwd_entry = tk.Entry(width=21, show="*")
passwd_entry.grid(row=4, column=2)

visible = tk.BooleanVar(value=False)

def toggle():
    passwd_entry.config(show="" if visible.get() else "*")

checkbox = tk.Checkbutton(text="Show Password", variable=visible, command=toggle)
checkbox.grid(row=5 ,column=2)


gen = tk.Button(text="Generate Password", command=gen_passwd)
gen.grid(row=4, column=3)

add = tk.Button(text="Add", width=40, command=add_passwd)
add.grid(row=6, column=2, columnspan=2)

search = tk.Button(text="Search", command=search_passwd, width=15)
search.grid(row=2, column=3)


window.mainloop() 
