#Crie um dicionário {"prato": preço} com pelo menos 5 itens. Peça aoutilizador o nome
# de um prato e mostre o preço (ou uma mensagem caso não exista).

dici = {"Arroz doce": 4.0, "Mousse":3.5, "Lulas": 12.8, "Pato":9.0, "Bacalhau":24.5}

prato = input("Qual o nome do prato?")

if prato in dici:
    valor = dici["Pato"]
    print(f"{prato} custa {valor:.2f}€ ")
else:
    print(f" O prato {prato} não faz parte da ementa. ")
