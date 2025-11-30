# from tkinter import *
# x = 10
# y = 10
# okno = Tk()
# okno.title('таб лица умного жени')
# okno.geometry(f"{x*31}x{y*26}+750+400")
# okno.resizable(False,False)
# for ai in range(1,y+1):
#     for oi in range(1,x+1):
#         banna = Button(text=f"{ai* oi}",width = 3,state=["disabled"])
#         banna.grid(row=ai,column = oi)
# okno.mainloop()



import random
from tkinter import *
from functools import partial




widh = 700
heih = 700
words = ['я', 'малина', 'человек паук', 'тетрагидропиранилциклопентилтетрагидропиридопиридиновые', 'арбхвзжп', 'ааааааа', 'абвгдеёжзийклмнопрстуфхчцшщъыьэюяi','iба чотко']
wordi = []
errors = 0
def play_hangman():
    word = random.choice(words).lower()
    for i in word:
        if i == ' ':
            wordi.append('  ')
        else:
            wordi.append('_ ')

    global errors


    max_errors = 6
    kora = Tk()
    kora.title('веселица')
    kora.resizable(False,False)
    kora.config(cursor='pirate')
    kora.geometry(f'{len(word)*6+widh}x{heih}')
    text = Label(text="".join(wordi), font=("Arial", 14), height = 50, justify = 'left')
    alf = list('абвгдеёжзийклмнопрстуфхцчшщъыьэюяi* ')
    text.place(x=350-len(wordi)*5, y=-90)

    def death(widh,heih):
        blen = PhotoImage(file="skelet.png")
        sklt = Canvas(kora, height = heih, width = widh)
        sklt.create_image(100,190, anchor = NW, image = blen)
        sklt.pack()
    def ris(cacas):

        if errors == 6:
            cacas.create_line(125, 165, 150,240,width=2.5)
        if errors == 5:
            cacas.create_line(125, 165, 100,240,width=2.5)
        if errors == 4:
            cacas.create_line(125, 165, 125,90,width=2.5)
        if errors == 3:
            cacas.create_line(125, 90, 150,165,width=2.5)
        if errors == 2:
            cacas.create_line(125, 90, 100,165,width=2.5)
        if errors == 1:
            cacas.create_oval(110, 90, 140,50,width=2.5)
            cacas.create_line(125, 10, 125,50,width=2)
        if errors == 0:
            cacas.create_line(175, 290, 250,290,width=3.5)
            cacas.create_line(213, 290, 213,0,width=3.5)
            cacas.create_line(115, 10, 213,10,width=3.5)
        if errors == 7:
            death(widh,heih)


    def buka(buka, rwrdi, wrdi, text, idx):
        a = True
        buttons[idx].config(state="disabled")
        global errors
        if buka in rwrdi:
            for i in range(len(rwrdi)):
                if rwrdi[i] == buka:
                    a = False
                    wrdi[i] = buka+' '
        if a:
            errors += 1
        text["text"] = "".join(wrdi)
        ris(cacas)

    cacas = Canvas( width=250, height=300)
    cacas.pack(anchor=CENTER, expand=1)
    ris(cacas)
    a = 0
    figa = Frame(borderwidth=1, relief=SOLID)
    figa.pack(side='bottom')
    buttons = []
    for ai in range(1,4):
        for oi in range(1,13):
            try:
                kopka = Button(figa, text=f"{alf[a]}",width = 2,height = 2, command = partial(buka, alf[a], word, wordi, text, a) )
                kopka.grid(row=ai, column = oi, ipadx = 8, ipady = 4)
                buttons.append(kopka)
            except:
                continue
            a += 1
    kora.mainloop()
play_hangman()
