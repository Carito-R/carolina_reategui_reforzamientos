"""
Crea correctamente un diccionario con los campos de: nombre, edad, salario
y edad.
Convierte tu diccionario finalmente a una lista y muestra el resultado en la
terminal.
"""

empleado = {"nombre": "Elena", "edad": 28, "salario": 5000}

print("Datos del empleado: {}".format(empleado))

empleado_list = list(empleado)
print("Diccionario convertido en lista: {}".format(empleado_list))
