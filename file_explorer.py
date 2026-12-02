import tkinter as tk
from tkinter import filedialog as fd
import shutil as sd


class FileExplore:
    def __init__(self):
        pass

    def import_file(self):
        file = fd.askopenfilename()
        sd.copy(file, "C:\\Users\\hcps-steelejc\\OneDrive - Henrico County Public Schools\\code\\Nyarch\\usr\\imports")
        self.rt.destroy()



    def main_window(self):
        self.rt = tk.Tk() 
        self.rt.title("File Explorer")
        self.rt.geometry('300x300')

        options = ["Import File"]

        selected = tk.StringVar(self.rt)

        selected.set("None")

        qm = tk.OptionMenu(self.rt, selected, *options)

        qm.pack()

        sb = tk.Button(self.rt, text='Select', command=self.import_file)

        sb.pack()

        self.rt.mainloop()

