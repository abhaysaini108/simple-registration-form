from tkinter import *
from tkinter import messagebox

win = Tk()
win.title("Registration Form")
win.geometry("750x750")

def on_focus_in(e, entry, text):
    if entry.get() == text:
        entry.delete(0, END)
        entry.config(fg="black")

def on_focus_out(e, entry, text):
    if entry.get() == "":
        entry.insert(0, text)
        entry.config(fg="grey")

Label(win, text="Name :").grid(row=0, column=0)
Label(win, text="Roll No :").grid(row=2, column=0)
Label(win, text="ERP ID :").grid(row=4, column=0)
Label(win, text="Address :").grid(row=6, column=0)
Label(win, text="Course :").grid(row=8, column=0)

ent_name = Entry(win, fg="grey")
ent_name.insert(0, "enter")
ent_name.grid(row=0, column=2)
ent_name.bind("<FocusIn>", lambda e: on_focus_in(e, ent_name, "enter"))
ent_name.bind("<FocusOut>", lambda e: on_focus_out(e, ent_name, "enter"))

ent_roll = Entry(win, fg="grey")
ent_roll.insert(0, "enter")
ent_roll.grid(row=2, column=2)
ent_roll.bind("<FocusIn>", lambda e: on_focus_in(e, ent_roll, "enter"))
ent_roll.bind("<FocusOut>", lambda e: on_focus_out(e, ent_roll, "enter"))

ent_erp = Entry(win, fg="grey")
ent_erp.insert(0, "enter")
ent_erp.grid(row=4, column=2)
ent_erp.bind("<FocusIn>", lambda e: on_focus_in(e, ent_erp, "enter"))
ent_erp.bind("<FocusOut>", lambda e: on_focus_out(e, ent_erp, "enter"))

ent_address = Entry(win, fg="grey")
ent_address.insert(0, "enter")
ent_address.grid(row=6, column=2)
ent_address.bind("<FocusIn>", lambda e: on_focus_in(e, ent_address, "enter"))
ent_address.bind("<FocusOut>", lambda e: on_focus_out(e, ent_address, "enter"))

ent_course = Entry(win, fg="grey")
ent_course.insert(0, "enter")
ent_course.grid(row=8, column=2)
ent_course.bind("<FocusIn>", lambda e: on_focus_in(e, ent_course, "enter"))
ent_course.bind("<FocusOut>", lambda e: on_focus_out(e, ent_course, "enter"))

Label(win, text="Subject :").grid(row=10, column=0)
Checkbutton(win, text="Python").grid(row=10, column=2)
Checkbutton(win, text="Maths").grid(row=10, column=4)
Checkbutton(win, text="English").grid(row=10, column=6)
Checkbutton(win, text="P.V").grid(row=10, column=8)
Checkbutton(win, text="D.L.D").grid(row=10, column=10)

Label(win, text="Workshop :").grid(row=12, column=0)
lb1 = Listbox(win)
lb1.insert(1, "Python")
lb1.insert(2, "Java")
lb1.insert(3, "C")
lb1.insert(4, "C++")
lb1.grid(row=12, column=2)

LabelFrame(win, text="Gender").grid(row=14, column=0)
gender_var = StringVar(value="Male")
Radiobutton(win, text="Male", variable=gender_var, value="Male").grid(row=14, column=2)
Radiobutton(win, text="Female", variable=gender_var, value="Female").grid(row=14, column=4)
Radiobutton(win, text="Others", variable=gender_var, value="Others").grid(row=14, column=6)

def click():
    messagebox.showinfo("Thanks", "Your registration is successful")
    submit_btn.config(text="Thank You", bg="skyblue")

def press():
    win.destroy()

submit_btn = Button(win, text="Submit", command=click)
submit_btn.grid(row=20, column=1)

Button(win, text="Cancel", command=press).grid(row=20, column=3)

win.mainloop()
