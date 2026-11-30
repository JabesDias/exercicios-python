linha1 = input().split()
A = float(linha1[0])
B = float(linha1[1])
C = float(linha1[2])

pi = 3.14159

triangulo = (A * C)/2
raio = pi * (C ** 2)
trapezio = ((A + B) * C)/2
quadrado = (B ** 2)
retangulo = A * B

print(f"TRIANGULO: {triangulo:.3f}")
print(f"CIRCULO: {raio:.3f}")
print(f"TRAPEZIO: {trapezio:.3f}")
print(f"QUADRADO: {quadrado:.3f}")
print(f"RETANGULO: {retangulo:.3f}")
