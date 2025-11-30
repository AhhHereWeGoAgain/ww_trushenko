from tkinter import *
import random as f
a = 0
okak = Tk()
okak.geometry(f'400x350+{f.randint(0,1520)}+{f.randint(0,730)}')
okak["bg"] = "black"
okak.attributes('-fullscreen', True)
okak.resizable(False,False)
okak.overrideredirect(True)
okak.config(cursor='')
okak.attributes('-topmost', True)
okak.mainloop()



