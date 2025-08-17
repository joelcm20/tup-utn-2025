"""
Tuplas:
- Las tuplas son una colección de elementos inmutables
- Los elementos pueden ser de cualquier tipo
- Los elementos pueden ser accedidos por índice
- Los elementos pueden ser accedidos por slice
- Los elementos pueden ser accedidos por iteración
"""

# tupla de tipos iguales
tupla1 = ("elemento1", "elemento2", "elemento3")
print("\n", tupla1)

# tupla de tipos diferentes
tupla2 = ("elemento1", 2, {"clave": "valor"})
print("\n", tupla2)

# tupla accedida por índice
tupla3 = ("elemento1", "elemento2", "elemento3")
print("\n", tupla3[0])

# tupla accedida por slice
tupla4 = ("elemento1", "elemento2", "elemento3", "elemento4", "elemento5")
print("\n", tupla4[:3]) # elementos desde el principio hasta el índice 2
print("\n", tupla4[2:]) # elementos desde el índice 2 hasta el final
print("\n", tupla4[:]) # todos los elementos

# tupla accedida por iteración
tupla5 = ("elem1", "elem2", "elem3")
print("\n")
for elemento in tupla5:
    print(elemento, end=" ")