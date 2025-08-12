"""
Ingresar por consola 4 números mediante consola, crear un diccionario
donde los ‘key’ serán los números indicados y los valores serán los cubos de
las estos keys. Mostrar finalmente este diccionario.
"""

numeros = [3, 4, 2, 5]

i = 0
for numero in numeros:
    print(numero)
    numeros [i] = numero ** 3
    i += 1
print(numeros)

diccionario_num = {3:27, 4:64, 2:8, 5:125}
print(diccionario_num)





