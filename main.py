from tkinter import *
from datetime import date
root =Tk()
root.title("Getteing Strated with Widgets(Dont think ur safe if ur reading this ur not a coder or a programer or a teacher or a human Iknow im a menace)")
root.geometry("400x300")
lbl = Label(text = "Hey There!" , fg = "white", bg = "blue", height = 1, width = 300)
name_lbl = Label(text = "Full name" , bg = "light blue")
name_entry = Entry()
def display():
    name = name_entry.get()
    text_box.delete(1.0, END)
    greet = f"HEllo {name} \n"
    message = "Welcome to the applicaton \n Todays date is:"
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, str(date.today()))
text_box = Text(height = 3)
btn = Button(text = "Begin" , command = display, height = 1 , bg ="light blue", fg = "white" )
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
root.mainloop()
