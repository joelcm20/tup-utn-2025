cocina = ('cuchara', 'cuchillo', 'tenedor')

# Recorremos los elementos de la tupla
for cocinar in cocina:
    print(cocinar, end =' ') # Print esta usando \n para saltos de líneas

cosinaLista = list(cocina)
cosinaLista[0] = 'Plato'
cocina = tuple(cosinaLista) # Convertimos la lista de nuevo a tupla
print('\n', cocina)

# del cocina # esto es para eliminar una tupla