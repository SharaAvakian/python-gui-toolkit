import tkinter as tk
from tkinter import Entry

from pandas import wide_to_long

window = tk.Tk()
window.minsize(400, 400)
window.resizable(width=False, height=False)
window.title("Python GUI")

label = tk.Label(window, text="Hello World" , font=("Arial", 20))
label.pack(anchor="nw")

label["text"] = "Hello geralt"
label.config(text="dragonBorn")



def button_clicked():
    label["text"] = Entry.get(input)

button = tk.Button(window, text="Click Me", command=button_clicked)
button.pack(anchor="nw")


input = Entry(width=30)
input.pack(anchor="nw")







window.mainloop()