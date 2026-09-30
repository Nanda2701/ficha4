"""Agenda telefónica
Crie um programa que permita adicionar, pesquisar, atualizar e apagar
contactos, guardados como {"nome": {"telefone": ..., "email": ...}} (dicionário
de dicionários). Os dados iniciais deverão estar num ficheiro em formato
csv. Quando terminar o programa, atualize o ficheiro com os dados que se
encontram no dicionário."""

def adicionar():
    nome = input(" Como se chama? ")
    while nome in dados:
        nome = input(" Esse nome ja existe! Qual o novo nome (« fim » para cancelar )? ) ").title()
        if nome == "Fim":
            return

    telef = input(" Qual o numero de telefone? ")
    email = input(" Qual o numero de email? ")
    dados[nome] = {"telefone": telef, "email": email}
    print(dados)

def pesquisar():
    for chave, valor in dados.items():
        nome = chave
        telef = valor["telefone"]
        email = valor["email"]
        print(f"O ultilizador «{nome}» tem o nº de telefone «{telef}» e o seu e-mail é «{email}»")

def atualizar():
    nome = input(" Qual o nome do user que atualizar ? ").title()
    email = input(f" Qual o novo email do user {nome} ? ")
    telef = input(f" Qual o novo telefone do user {nome} ? ")

    dados[nome] = {"telefone": telef, "email": email}

def apagar():
    nome = input(" Qual o nome do user que eliminar ? ").title()
    if nome in dados:
        del (dados[nome])
    else:
        print(" Esse nome nâo existe!")

def gravar():

    linhas = []
    for chave, valor in dados.items():
        nome = chave
        telef = valor["telefone"]
        email = valor["email"]
        frase = nome + " ; " + telef + " ; " + email
        linhas.append(frase)

    conteudo = "\n".join(linhas)
    with open("dados.csv", "w", encoding="utf-8") as fp:
        fp.write(conteudo)


###################################################################################################3
dados = {}
with open("dados.csv", "r", encoding="utf-8") as fp:
    agenda = fp.read().split("\n") #lista de linhas sem \n em cada uma das linhas
    for linha in agenda:
        info = linha.split(";")
        nome = info[0]
        telef = info[1]
        email = info[2]
        dados[nome] = {"telefone": telef, "email": email}


while True:
    print("\n1) Adicionar\n2) Pesquisar")
    print("3) Atualizar \n4) Apagar \n5) Sair")
    op = input("\n\t Qual a sua Opção ?")

    match op:
        case "1":
            adicionar()
        case "2":
            pesquisar()
        case "3":
            atualizar()
        case "4":
            apagar()
        case "5":
            gravar()
            break
        case _ :
            print("Opcao invalida.")

    input(" Carregue « Enter » para continuar...")
















