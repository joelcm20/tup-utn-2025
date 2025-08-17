# Dada la siguiente tupla
tupla = (13, 1, 8, 3, 2, 5, 8)
# crea una lista que solo incluya los números menores a 5 e imprime la lista


lista = []
for n in tupla:
    if n < 5:
        lista.append(n)
print(lista)