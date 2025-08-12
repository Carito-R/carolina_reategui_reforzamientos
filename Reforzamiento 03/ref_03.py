"""
Escribe un programa que reciba dos flotantes, luego estos pasarán a
ser convertidos en enteros. Indique si el primero es múltiplo del
segundo. Usar mod para la verificación si el residuo es 0
"""

num_1 = 25.50
num_2 = 40.25

num_1_1 = int(num_1)
num_2_1 = int(num_2)


# Usamos el operador módulo (%)
if num_1_1 % num_2_1 == 0:
    print(f"{num_1_1} es múltiplo de {num_2_1}.")
if num_1_1 % num_2_1 > 0:
    print(f"{num_1_1} NO es múltiplo de {num_2_1}.")
