nombres = ["Naty", "Osvaldo", "Lily", "Ariel"]
print(nombres)

# Preguntamos cuantos elementos tiene la lista
print(len(nombres)) # le pasamos como parametro la lista

# Agregamos un elemento
nombres.append('Marcelo')
nombres.append([1, 2, 3])
nombres.append(True)
nombres.append(10.45)
nombres.append(7)
print(nombres)

# Insertamos un elemento en una posicion especifica
nombres.insert(1, 'Alberto')
print(nombres)
nombres.insert(3, 'Debora')
print(nombres)

# Eliminamos un elemento
nombres.remove('Alberto')
print(nombres)

# Eliminamos el ultimo elemento
nombres.pop()
print(nombres)

# Eliminamos un indice especifico
del nombres[2]
print(nombres)

# Eliminar, borrar o limpiar todos los elementos de la lista
nombres.clear()
print(nombres)

# Eliminar la lista completa
del nombres
print(nombres)