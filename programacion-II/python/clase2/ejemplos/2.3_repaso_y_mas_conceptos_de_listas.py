'''
REPASO Y CONCEPTOS DE LISTAS    
'''

# Concatenamos listas
lista1 = [1,2,3,1]
lista2 = [4,5,6,1]
lista3 = lista1+lista2
print(lista3)

lista3.extend([7,8,9,1])
print(lista3)
print(lista3.index(5))
#print(lista3.index(0)) # Arroja error porque no existe el elemento

# Como saber cuantos valores hay dentro de la lista
print(lista3.count(1)) # Cuenta cuantos valores iguales hay

# Para poner al reves una lista
lista3.reverse()
print(lista3)

# Para que una lista se multiplique repitiendo sus elementos
lista3 = lista3 * 2
print(lista3)

# Métodos de ordenamiento
lista3.sort() # Ordena de menor a mayor
print(lista3)
lista3.sort(reverse=True) # Ordena de mayor a menor
print(lista3)
