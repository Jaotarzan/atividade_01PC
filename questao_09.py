# Faça um algoritmo que leia a idade de uma pessoa expressa em dias e mostre-a
# expressa em anos, meses e dias.
import math

dias = int(input('Informe sua idade em dias:'))

anos = math.floor(dias / 365)

meses = math.floor(anos * 12)


print(f'Sua idade expressa em anos é: {anos} anos, em meses é: {meses} meses e em dias é: {dias} dias')