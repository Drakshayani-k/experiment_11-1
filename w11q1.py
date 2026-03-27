#24331A05D4
#GUI program to display Hello World using Tkinter
from tkinter import *
root=Tk()
root.title("Hello World GUI")
root.geometry("300x200")
label=Label(root,text="Hello World",font=("Arial",16))
label.pack(pady=50)
root.mainloop()