"""Crea una lista vacía, luego ingresa sus valores (10 valores numéricos) y
finalmente muestra la suma y la media de los números ingresado
insertados en la terminal
"""

lista = []

print("Mi lista numérica es la siguiente: {} ". format(lista))

lista.append(4)
lista.append(7)
lista.append(20)
lista.append(11)
lista.append(15)
lista.append(8)
lista.append(10)
lista.append(23)
lista.append(12)
lista.append(9)

print("Mi nueva lista actualizada es: {}". format(lista))

suma_lista = sum(lista)
media_lista = sum(lista)/len(lista)

print("Suma de la lista es: {}". format(suma_lista))
print("Media de la lista es: {}". format(media_lista))
