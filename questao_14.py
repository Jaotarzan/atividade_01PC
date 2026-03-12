# Faça um algoritmo que leia as medidas dos 4 lados de um terreno, o preço de um
# mourão e o preço de um metro de arame farpado. Deve ser escrito:
# • o número de mourões necessários para cercar o terreno, colocando um mourão a
# cada 3 metros;
# • o gasto total, o gasto em mourões e o gasto em arame, supondo que a cerca seja
# feita com 4 fios de arame.
import math

lados = []

for i in range(4):
    lados.append(float(input(f'informe a medida do lado {i+1} do terreno em metros:')))

preco_mourao = float(input('informe o preço do mourão:'))
preco_arame = float(input('informe o valor do metro do arame farpado:'))

perimetro = sum(lados)

total_mourao = math.ceil(perimetro / 3) * preco_mourao
total_arame = (perimetro * preco_arame) * 4

print(f'O total gato em mourões é: {total_mourao:.2f}R$, o total gasto com arame é: {total_arame:.2f}R$, o total da cerca é: {(total_arame + total_mourao):.2f}')