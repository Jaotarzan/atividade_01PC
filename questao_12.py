# Faça um algoritmo que leia o salário bruto mensal de um funcionário, calcule e
# mostre os valores conforme modelo abaixo:

sal_bruto = float(input('informe o seu salário bruto:'))

sal_liq = sal_bruto - (sal_bruto * (0.15 + 0.11 + 0.03))

print(f'Salário Bruto {sal_bruto}:R$ \n(-) IR (15%) {sal_bruto * 0.15} :R$ \n(-) INSS (11%) {sal_bruto * 0.11} :R$ \n(-) Sindicato (3%) {sal_bruto * 0.03} :R$ \nSalário Líquido {sal_liq} :R$')