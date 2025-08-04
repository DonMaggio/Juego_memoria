import os
import time
import random

nivel = 1

input("Presiona ENTER para empezar el juego")

def get_secuencia(nivel):
    return (''.join(str(random.randint(0, 9)) for _ in range(nivel)))

while True:
    secuencia = get_secuencia(nivel)
    print(f"Nivel: {nivel}")
    print(f"Memorizar: {secuencia}")

    time.sleep(1.5)
    os.system("cls")

    intento = input(f"Ingrese secuencia: ")

    if intento == secuencia:
        print("Correcto Susana!!")
        nivel += 1
        time.sleep(1.5)
        os.system("cls")

    else:
        print(f"Incorrecto, el numero es {secuencia}")
        print(f"Llegaste al nivel {nivel}")
        break
