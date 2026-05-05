lista_nome = []
lista_idade = []

for i in range(1,11):
    nome = input("Digite seu nome: ")
    lista_nome.append(nome)

    idade = int(input("Digite sua idade: "))
    lista_idade.append(idade)

print("Pessoas maiores de idade: ")

for i in range(10):
    if lista_idade[i] >= 18:
        print(lista_nome[i])