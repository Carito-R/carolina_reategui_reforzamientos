"""
Crea un programa que calcule el Índice de Masa Corporal (IMC) de
una persona.
La fórmula es: IMC = peso (kg)/altura (m)2

En el mensaje también indicar el nombre de la persona indicando su
IMC.
"""

peso = 60
altura_2 = 1.60 ** 2
IMC = peso / altura_2
paciente = "Cecilia"
print(IMC)

print("El IMC de {} es: {}". format(paciente, f"{IMC:.1f}"))
