import random

lista = []

for i in range(10):
    numero = random.randint(1, 10)
    lista.append(numero)

print(lista)

numero_usuario = int(input("Digite um número para mostrar quantidade que aparece: "))
print(lista.count(numero_usuario))