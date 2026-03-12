#Faça um algoritmo que leia os valores a, b, c, d, e, f, e calcule x e y.

a = float(input('Informe o valor de a:'))
b = float(input('Informe o valor de b:'))
c = float(input('Informe o valor de c:'))
d = float(input('Informe o valor de d:'))
e = float(input('Informe o valor de e:'))
f = float(input('Informe o valor de f:'))


x = (c*e - b*f) / (a*e - b*d)

y = (a*f - c*d) / (a*e - b*d)

print(f'Os valores de X e Y, X: {x:.2f}; Y: {y:.2f} ')