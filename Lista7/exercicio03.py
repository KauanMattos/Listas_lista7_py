import random

lista = []

for i in range(20):
    numero = random.randint(1, 50)
    lista.append(numero)

print(f"Lista:", lista)
print(f"Soma:", sum(lista))
print(f"Maior:", max(lista))
print(f"Lista:", min(lista))