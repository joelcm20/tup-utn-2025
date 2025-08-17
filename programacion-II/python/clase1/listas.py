"""
Listas:
- Son una colección de elementos
- Los elementos pueden ser de cualquier tipo
- Los elementos pueden ser mutables
- Los elementos pueden ser duplicados
- Los elementos pueden ser ordenados
- Los elementos pueden ser indexados
- Los elementos pueden ser accedidos por índice
- Los elementos pueden ser accedidos por slice
- Los elementos pueden ser accedidos por iteración
- Se puede insertar elementos en una posicion específica
- Se puede eliminar elementos
"""

# lista de tipos iguales
lista1 = ["elemento1", "elemento2", "elemento3"]

# lista de tipos diferentes
lista2 = ["elemento1", 2, {"clave": "valor"}]

# lista mutables
lista3 = ["elemento1", "elemento2", "elemento3"]
lista3[0] = "otro elemento"

# lista duplicados
lista4 = ["elemento1", "elemento2", "elemento3", "elemento1"]

# lista ordenada
lista5 = ["elemento1", "elemento2", "elemento3"]
lista5.sort() # ordena la lista

# lista indexada
lista6 = ["elemento1", "elemento2", "elemento3"]
print(lista6[0]) # primer elemento
print(lista6[-1]) # ultimo elemento

# lista accedida por índice
lista7 = ["elemento1", "elemento2", "elemento3"]
print(lista7.index("elemento2")) # posición del elemento

# lista accedida por slice
lista8 = ["elemento1", "elemento2", "elemento3", "elemento4", "elemento5"]
print(lista8[1:4]) # elementos desde el índice 1 hasta el índice 3
print(lista8[:3]) # elementos desde el principio hasta el índice 2
print(lista8[2:]) # elementos desde el índice 2 hasta el final
print(lista8[:]) # todos los elementos

# lista accedida por iteración
lista9 = ["elemento1", "elemento2", "elemento3"]
for elemento in lista9:
    print(elemento)
    
# insertar elementos en una posicion específica
lista10 = ["elemento1", "elemento2", "elemento3"]
lista10.insert(1, "otro elemento")
print(lista10)

# eliminar elementos
lista11 = ["elemento1", "elemento2", "elemento3", {"clave": "valor"}]
del lista11[0] # elimina el elemento en la posición 0
lista11.remove({"clave": "valor"}) # elimina el elemento
print(lista11)

# eliminar y retornar el último elemento
lista12 = ["elemento1", "elemento2", "elemento3"]
elemento = lista12.pop()
print(elemento)

# eliminar todos los elementos
lista13 = ["elemento1", "elemento2", "elemento3"]
lista13.clear()
print(lista13)