from tkinter import *
from posicao import *

fonte = ("Comic Sans MS", 14, "bold")

jan = Tk()
jan.title("Esticar linhas e colunas com GRID")
jan.iconbitmap("cinel.ico")
jan.geometry(centrar(jan,560,300))

l1 = Label(jan,text="Label 1",fg="white",bg= "red",font=fonte, width=15)
l2 = Label(jan,text="Label 2",fg="white",bg= "green",font=fonte, width=15)
l3 = Label(jan,text="Label 3",fg="white",bg= "blue",font=fonte, width=15)
l4 = Label(jan,text="Label 4",fg="white",bg= "brown",font=fonte, width=15)
l5 = Label(jan,text="Label 5",fg="white",bg= "lightblue",font=fonte, width=15)
l6 = Label(jan,text="Label 6",fg="white",bg= "Orange",font=fonte, width=15)
l7 = Label(jan,text="Label 7",fg="white",bg= "lightgreen",font=fonte, width=15)

l1.grid(row=0, column=0, rowspan=2, sticky="ns") #ocupa 2 linhas e estica de Norte a Sul
l2.grid(row=0, column=1)
l3.grid(row=0, column=2)
l4.grid(row=1, column=1, columnspan=2, sticky="we")
l5.grid(row=2, column=0, columnspan=2, sticky="we")
l6.grid(row=2, column=2,rowspan=2, sticky="ns")
l7.grid(row=3, column=0, columnspan=2, sticky="we")




jan.mainloop()