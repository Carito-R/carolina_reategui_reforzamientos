"""
Ingresar por consola el tamaño de una lista, luego empezarás a ingresar los
datos mediante consola también (5 compañías relacionadas con al mundo de
TI) y harás una copia donde adrede agregarás nombres que estarán
repetidos (mediante consola) para que finalmente muestres otra lista donde
solo se mostrará los nombres no repetidos y también te mostrará la lista
inicial
"""

empresas = []
print("Mi lista de empresas es: {}".format(empresas))

empresas.append("Google")
empresas.append("Facebook")
empresas.append("Yahoo")
empresas.append("IBM")
empresas.append("Microsoft")

print("Mi lista de empresas actualizada: {}".format(empresas))
empresas_2 = empresas.copy()

print("Mi lista de empresas actualizada: {}".format(empresas_2))
empresas_2.append("Google")
empresas_2.append("Google")
empresas_2.append("Yahoo")

empresas_3 = empresas.copy()
print("Mi lista de empresas actualizada: {}".format(empresas_2))
print("Lista inicial: {}".format(empresas_3))
