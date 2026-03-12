# O custo ao consumidor de um carro novo é a soma do custo de fábrica com a
# porcentagem do distribuidor e dos impostos (aplicados ao custo de fábrica).
# Supondo que a porcentagem do distribuidor seja de 28% e os impostos de 45%,
# escrever um algoritmo que leia o custo de fábrica de um carro e escreva o custo ao
# consumidor.

valor_bruto = float(input('informe o valor de fábrica do veículo:'))

valor_líquido = (valor_bruto * 0.28) + (valor_bruto * 0.45) + valor_bruto

print(f'O valor final do veículo é: {valor_líquido:.2f} R$')