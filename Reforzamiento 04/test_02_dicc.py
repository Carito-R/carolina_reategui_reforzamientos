"""
Agrega un nuevo key llamado “dni” con su respectivo valor y luego mostrar
el valor del salario y DNI en consola. También elimina el key edad de tu
diccionario, incluyendo su valor. Mostrar finalmente el diccionario
actualizado.
"""

empleado = {"nombre": "Elena", "edad": 28, "salario": 5000}

empleado['DNI'] = "02497366"
empleado["salario"]
empleado["DNI"]
print(empleado['salario'])
print(empleado['DNI'])
print("Datos actualizados: {}".format(empleado))

del empleado["edad"]

print("Datos del empleado actualizado: {}".format(empleado))
