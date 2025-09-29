
import random


numero_secreto = random.randint(0,100)
intentos = 0
cantidad_max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el número secreto")

while not adivinado and intentos < cantidad_max_intentos:
    numero = int(input("Introduce un número del 1 al 99: "))

    if numero == numero_secreto:
        print("Felicitaciones, adivinaste")
        adivinado = True

    elif numero < numero_secreto:
        print("El número es mayor al ingresado")

    else: 
        print("El número es menor al ingresado")

    intentos += 1

if not intentos < cantidad_max_intentos:
    print("Game Over")