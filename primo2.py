import time
import math
x = int(input("Enter a number:"))

def es_primo(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = int(math.sqrt(n)) + 1
    for i in range(3, limit, 2):
        if n % i == 0:
            return False
    return True

inicio = time.time()
print("Es primo" if es_primo(x) else "No es primo")
print("Tiempo:", time.time() - inicio, "segundos")


