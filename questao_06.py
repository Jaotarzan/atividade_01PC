# Faça um algoritmo que leia as coordenadas de dois pontos, P1 (x1, y1) e P2 (x2, y2)
# respectivamente, e calcule e escreva a distância entre eles.
import math

p1x = float(input('informe a coordena de X do primeiro ponto:'))
p1y = float(input('informe a coordena de y do primeiro ponto:'))

p2x = float(input('informe a coordena de X do segundo ponto:'))
p2y = float(input('informe a coordena de y do segundo ponto:'))

distancia = math.sqrt((p2x - p1x)**2 + (p2y - p1y)**2)

print(f'a distância entres os pontos é: {distancia:.2f}')