from tkinter import *
from tkinter import Checkbutton

def ver():
    gostos = []
    if marca1.get():
        gostos.append(r1["text"])
    if marca2.get():
        gostos.append(r2["text"])
    if marca3.get():
        gostos.append(r3["text"])

    print(gostos)

###################################################################################
jan = Tk()
jan.geometry("300x300")

marca1 = IntVar() #variavel que partillha valor no grupo dos sexos
marca2 = IntVar()
marca3 = IntVar()

zona = LabelFrame(jan, text="Escolha as marcas favoritas....")
zona.pack(expand=True, fill=BOTH,padx=50,pady=50)


r1 = Checkbutton(zona, text="BMW", variable=marca1)
r2 = Checkbutton(zona, text="VW", variable=marca2)
r3 = Checkbutton(zona, text="Skoda", variable=marca3)


r1.pack(anchor="w")
r2.pack(anchor="w")
r3.pack(anchor="w")

botao = Button(zona,text="Verificar", command=ver)
botao.pack()

jan.mainloop()