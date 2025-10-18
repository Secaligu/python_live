import random

def generar_numero_aleatorio():
    return random.randint(1, 20)

numero = generar_numero_aleatorio()
   
play = input(f"bro! adivina el numero que estoy pensando entre 1 y 20: ")
while True:
    if int(play) < numero:
        play = input("nop, muy bajo bro! intenta de nuevo: ")
    elif int(play) > numero:
        play = input("nop, ⬆️ muy alto ⬆️ bro! intenta de nuevo: ")
    else:
        print("siiii,🎉Felicidades bro🎉! adivinaste el numero")
        break
    

