# O governador acaba de liberar R$ 1.000.000.000,00 para construção de casas
# populares. Cada casa custa o equivalente a 90 salários mínimos. Faça um algoritmo
# que leia o valor do salário mínimo e calcule a quantidade de casas que podem ser
# construídas com o recurso liberado.
import math

sal_min = float(input('informe o salário mínimo:'))

casas = math.floor(1000000000 / (90 * sal_min))

print(f'o total de casas que serão construídas é: {casas}')
