"""
Escribe un programa que convierta cierta cantidad de soles a dólares, usando un tipo de cambio que
se proporciona en el programa. Estos valores estarán dentro de sus variables respectivamente.
La salida mostrará tres cambios que hagas respectivamente de tres montos a convertir.
"""

# Conversor de dólares a soles

tipo_cambio = 3.54
dolares = 1250
soles = dolares * tipo_cambio
print(soles)

dolares_1 = 830
soles_1 = dolares_1 * tipo_cambio
print(soles_1)

dolares_2 = 960
soles_2 = dolares_2 * tipo_cambio
print(soles_2)

print(f"S/.{soles:.2f} soles equivalen a aproximadamente ${dolares:.2f} dólares.")
print(f"S/.{soles_1:.2f} soles equivalen a aproximadamente ${dolares_1:.2f} dólares.")
print(f"S/.{soles_2:.2f} soles equivalen a aproximadamente ${dolares_2:.2f} dólares.")
