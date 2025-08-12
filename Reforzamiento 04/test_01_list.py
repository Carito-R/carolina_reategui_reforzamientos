"""
Escribir un programa donde ingresarás el tamaño de la lista mediante
consola, este tamaño servirá para ingresar una cantidad X de nombres de
alumnos. Ingresarás los nombres mediante consola también.
Se quiere mostrar finalmente el tamaño de la lista y todos los nombres de
la lista que fueron ingresados.
"""

nombres = []

print("Los integrantes de mi grupo, son los siguientes: {}". format(nombres))
print("Tamaño de mi lista: {}".format(len(nombres)))

nombres.append("Cecilia")
nombres.append("Steve")
nombres.append("Macarena")

print("Mi lista actualizada de compañeros, es la siguiente: {}". format(nombres))
print("Tamaño de mi lista actualizada: {}".format(len(nombres)))
