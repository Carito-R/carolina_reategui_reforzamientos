"""
Crear un diccionario con 6 departamentos del país.
- Borrar cualquier departamento, usando la palabra reservada del.
- Actualizar el penúltimo departamento por otro.

- Comprobar que no existe este departamento borrado dentro del
diccionario.
"""

departamentos = {'dep1': "Lima", 'dep2': "Ucayali", 'dep3': "Amazonas", 'dep4': "Junin", 'dep5': "Tumbes"}

print("Lista de departamentos: {}".format(departamentos))

del departamentos['dep3']

print("Nueva lista: {}".format(departamentos))
departamentos["dep4"] = "Puno"

print("Nueva lista: {}".format(departamentos))
