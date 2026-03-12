# Faça um algoritmo que leia o tempo de duração de um evento em uma fábrica
# expressa em segundos e mostre-o expresso em horas, minutos e segundos.

seg = int(input('Informe a duração do evento em segundos:'))

min = seg / 60

horas = min / 60

print(f'A duração do evento em horas foi: {horas:.2f}h em minutos {min:.2f}min e em segundos {seg}s')