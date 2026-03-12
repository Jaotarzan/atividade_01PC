# Faça um algoritmo que leia as 3 notas de um aluno e calcule e escreva a média final
# deste aluno. Considerar que a média é ponderada e que o peso das notas é: 2,3 e 5,
# respectivamente.

nota_01 = float(input("Informe a primeira nota:"))
nota_02 = float(input("Informe a segunda nota:"))
nota_03 = float(input("Informe a terceira nota:"))

media = ((nota_01 * 2) + (nota_02 * 3) + (nota_03 * 5)) / (2 + 3 + 5)

print(f'A média do aluno é: {media:.1f}')