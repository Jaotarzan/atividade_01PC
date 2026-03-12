# Faça um algoritmo que calcule o volume de uma lata de óleo. Escreva o resultado.
import math

raio = float(input("informe o Raio da lata em cm:"))

altura = float(input("informe a altura da lata em cm:"))

volume = (raio**2) * math.pi * altura

print(f'O volume da lata é {volume:.2f} cm³')