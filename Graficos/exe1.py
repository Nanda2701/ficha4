###Biblioteca
from tkinter import *
from posicao import centrar

#Variaveis
ularg = 300
usalt = 100

##
user = Tk()
user.title("Frames")
user.geometry(centrar(user,ularg,usalt))
user.iconbitmap("cinel.ico")

##################################################################
f1 = Frame(user)
f2 = Frame(user)

f1.pack()
f2.pack(pady=5)

#f1
utili = Label(f1, text="Utilizador:")
utiliz = Entry(f1)
utili.grid(row=0, column=0)
utiliz.grid(row=0, column=1)

passw = Label(f1, text="Password:")
passwo = Entry(f1)
passw.grid(row=1, column=0)
passwo.grid(row=1, column=1)

#f2
logi = Button(f2,text="Login", height=2)
logi.grid(row=0, column=0)



user.mainloop()
