numero_multiplicador = int(input("Ingrese el número para multiplicar: "))

for i in range(1, 13):
    resultado = numero_multiplicador * i
    print(f"{numero_multiplicador} x {i} = {resultado}")
