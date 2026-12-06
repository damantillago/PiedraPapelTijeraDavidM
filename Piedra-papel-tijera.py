import random


victorias = 0
derrotas = 0
empates = 0
opc = ""

while opc != "4":
    print("\n=========== BIENVENIDO A PIEDRA, PAPEL O TIJERA ===========")
    print("1. Jugar")
    print("2. Ver reglas")
    print("3. Resultados finales")
    print("4. Salir")

    opc = input("Elige una opción (1-4): ")

    if opc == "1":
        print("Iniciando partida...")
        print("1. Piedra | 2. Papel | 3. Tijera")
        jugador = input("Elige tu jugada (1-3): ")
       
        pc = str(random.randint(1, 3))

        if pc == "1":
            print("La computadora eligió: Piedra")
        elif pc == "2":
            print("La computadora eligió: Papel")
        else:
            print("La computadora eligió: Tijera")

        
        if jugador == pc:
            print("¡Empate!")
            empates = empates + 1
        elif (jugador == "1" and pc == "3") or (jugador == "2" and pc == "1") or (jugador == "3" and pc == "2"):
            print("¡Ganaste la ronda!")
            victorias = victorias + 1
        elif jugador == "1" or jugador == "2" or jugador == "3":
            print("Perdiste la ronda.")
            derrotas = derrotas + 1
        else:
            print("Jugada no válida, elige 1, 2 o 3.")

    elif opc == "2":
        print("Reglas: Piedra gana a Tijera, Tijera gana a Papel y Papel gana a Piedra.")
    elif opc == "3":
        print(f"Marcador -> Victorias: {victorias} | Derrotas: {derrotas} | Empates: {empates}")
    elif opc == "4":
        print(f"Resultados finales -> Victorias: {victorias} | Derrotas: {derrotas} | Empates: {empates}")
        print("¡Gracias por jugar!")
    else:
        print("Opción inválida.")
