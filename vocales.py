ingresar_palabra = input("Enter a word: ")

vocales = ('a', 'e', 'i', 'o', 'u')
consonantes = ('b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 
               'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'y', 'z')

contador_V = 0
contador_C = 0

for letra in ingresar_palabra.lower():
    if letra in vocales:
        contador_V += 1
    elif letra in consonantes:
        contador_C += 1

print("Número de vocales:", contador_V)
print("Número de consonantes:", contador_C)
print("Número de letras totales:", contador_V + contador_C)