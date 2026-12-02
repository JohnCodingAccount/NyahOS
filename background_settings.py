import tkinter as tk
from tkinter import filedialog as fd
import shutil as sd


class BackdropMenu:
    def __init__(self):
        pass

    def select(self):
        file = fd.askopenfilename(initialdir="C:\\Users\\hcps-steelejc\\OneDrive - Henrico County Public Schools\\code\\Nyarch\\usr")
        with open("config.paw", "w") as f:
            f.write(file)
        self.rt.destroy()
         



    def main_window(self):
        self.rt = tk.Tk() 
        self.rt.title("File Explorer")
        self.rt.geometry('200x200')

        options = ["Select Background"]

        selected = tk.StringVar(self.rt)

        selected.set("None")

        qm = tk.OptionMenu(self.rt, selected, *options)

        qm.pack()

        sb = tk.Button(self.rt, text='Select', command=self.select)

        sb.pack()

        self.rt.mainloop()

