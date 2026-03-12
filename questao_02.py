# Faça um algoritmo que leia uma temperatura em graus Fahrenheit e converta e
# mostre em graus Centígrados.

fahrenheit = float(input('informe a temperatura em fahrenheit: '))

celsius = (fahrenheit - 32 ) * 5 / 9

print(f'A temperatura em celsius é: {celsius:.2f}°C')