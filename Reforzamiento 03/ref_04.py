"""
Crea un programa que tome un número decimal (con 6 número en la
parte decimal) e imprima ese número con:
1 decimal, 2 decimales y 4 decimales
"""

dec = 3.456234

print("El valor decimal es: {}". format(f"{dec:.1f}"))
print("El valor decimal es: {}". format(f"{dec:.2f}"))
print("El valor decimal es: {}". format(f"{dec:.4f}"))
