import random

def mostrar_menu():
    print("\n=========== BIENVENIDO A PIEDRA, PAPEL O TIJERA ===========")
    print("1. Jugar")
    print("2. Ver reglas")
    print("3. Resultados finales")
    print("4. Salir")
    opcion = input("Elige una opción (1-4): ")
    return opcion

def jugada_computadora():
    pc = str(random.randint(1, 3))
    return pc

def evaluar_ganador(jugador, pc):
    if jugador == pc:
        return "empate"
    elif (jugador == "1" and pc == "3") or (jugador == "2" and pc == "1") or (jugador == "3" and pc == "2"):
        return "ganaste"
    elif jugador == "1" or jugador == "2" or jugador == "3":
        return "perdiste"
    else:
        return "invalida"
