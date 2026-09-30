"""Simule o stock de uma loja com um dicionário {"produto": quantidade}.Implemente um menu com opções para:
adicionar produto, remover produto, atualizar quantidade e listar todo o stock. Os dados iniciais deverão estar
num ficheiro em formato csv. Quando terminar o programa,atualize o ficheiro com os dados que se encontram no dicionário.
import csv"""

###Funçoes
def adicionar():
    produto = input("Digite o nome do produto: ")
    quant = int(input(f"Digite a quantidade de produtos {produto}?"))
    dici[produto] = quant

def remover():
    nome = input("Qual o produto que deseja remover?")
    if nome in dici:
        del(dici[nome])
    else:
        print("Esse produto não existe")

def atualizar():
    nome = input("Qual o nome do produto aatualizar a quantidade?")
    novaqt = int(input(f"Qual a nova quantidades do produto {nome}?"))
    dici[nome] = novaqt

def listar():
    for nome,qt in dici.items():
        print(f"{qt:04d} - {nome}")


def sair():
    lista_linha = []
    for nome,qt in dici.items():
        linha = nome + ";" + str(qt)
        lista_linha.append(linha)

    conteudo = "\n".join(lista_linha)
    with open("stock.csv", "w", encoding="utf-8") as fp:
        fp.write(conteudo)




####################################script inicial######################################################

dici = {}
##carregar dados  para o dicionario

with open("Stock.csv", "r", encoding="utf-8") as fp:
    dados = fp.read().split("\n")

##carregar para dicionario
#separar nome das quantidades para cada linha
#dados = ["bolsa;20", "blusa;10", .....]
for linha in dados:
    info = linha.split(";")
    nome = info[0]
    qt = int(info[1])
    dici[nome] = qt

print(dici)

while True:
    print("\n\n\n\n1) Adicionar\n2) Remover produto:")
    print("3) Atualizar Quantidade\n4) Listar stock\n5) Sair\n")
    op = input("Escolha uma Opção")
    match op:
        case "1":
            adicionar()
        case "2":
            remover()
        case "3":
            atualizar()
        case "4":
            listar()
        case "5":
            sair()
            break
        case _ :
            print("Opcao invalida.")

    input(" Carregue « Enter » para continuar...")















