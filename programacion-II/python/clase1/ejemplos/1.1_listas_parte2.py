nombres = ["Naty", "Osvaldo", "Lily", "Ariel"]
print(nombres)

print(nombres[0:2]) # Imprime desde el 0 al 1 pero no el indice 2
# ir al inicio de la lista al indice (sin incluirlo)
print(nombres[:3]) # Imprime desde el inicio hasta el indice 3
print(nombres[1:]) # Imprime desde el indice 1 hasta el final de la lista
nombres[2] = 'Liliana'
nombres[0] = 'Natalia' # Cambia el valor del indice 0
print(nombres) # Imprime la lista actualizada
# Iterar una lista
for nombre in nombres: # nombre es singular, la lista es plural
    print(nombre)
else:
    print("Se acacbaron los nombres en la lista")