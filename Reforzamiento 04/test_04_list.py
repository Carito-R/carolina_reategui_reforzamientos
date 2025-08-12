"""
Tienes una lista con 5 nombres de estudiantes. Crear un programa que te pedirá ingresar el nombre de un estudiante, la cuál será eliminada de lista
inicial en caso que no exista en la lista mostrar un mensaje donde indique que no se encuentre en la lista y luego esta será agregada a la lista.
Finalmente mostrar la lista actualizada en consola.
"""

estudiantes = ["Martha", "Lucas", "Bryan", "Sol", "Veronica"]

print("Lista original de estudiantes:")
print(estudiantes)

nombre = input("Ingresa el nombre del estudiante: ")

if nombre in estudiantes:
    estudiantes.remove(nombre)
    print(f"{nombre} fue eliminado de la lista.")
else:
    print(f"{nombre} no se encuentra en la lista. Será agregado.")
    estudiantes.append(nombre)

print("Lista actualizada de estudiantes:")
print(estudiantes)
