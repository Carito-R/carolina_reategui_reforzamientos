"""
Crear un programa donde tendrás una lista con 6 departamentos,
el programa te pedirá ingresar 2 departamentos el cual el segundo
departamento que ingreses sustituirá al primero de la lista.
"""

departamentos = ["Huanuco", "Trujillo", "Loreto", "Lima", "Ucayali", "Arequipa"]

print("Los departamentos visitados son los siguientes: {}". format(departamentos))

departamentos.insert(5, "Puno")
departamentos.insert(0, "Cusco")

print("Mi lista actualizada de departamentos visitados es: {}". format(departamentos))
