# Maria quer saber quantos litros de gasolina precisa colocar em seu carro e quanto
# vai gastar para fazer uma viagem até a casa de sua irmã. Faça um algoritmo que
# leia:
# • A distância da casa de Maria até sua irmã;
# • O consumo do carro de Maria (KM rodados / litro);
# • O preço da gasolina (litro).
# E mostre as informações que Maria necessita.

distancia = float(input('informe a distância da casa de sua irmã em KM:'))

consumo = float(input('Qual o consumo de seu veículo em KM/L:'))

preco = float(input('Informe o preço da gasolina atualmente:'))

litros = distancia / consumo

custo = litros * preco

print(f'Você precisará de {litros:.2f}L para chegar a casa de sua irmã e gastará {custo:.2f} R$ em combustível')