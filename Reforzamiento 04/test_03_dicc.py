"""
Convertir tu diccionario a una lista y mostrar en consola el tipo de datos
final que tienes.
"""

empleado = {'nombre': 'Elena', 'edad': 28, 'salario': 5000, 'DNI': '02497366'}

print("Datos del empleado: {}".format(empleado))

empleado_list = list(empleado)

print("Diccionario convertido en lista: {}".format(empleado_list))
