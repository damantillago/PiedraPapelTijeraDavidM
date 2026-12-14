import Libreriappt

victorias = 0
derrotas = 0
empates = 0
opc = ""

while opc != "4":
    opc = Libreriappt.mostrar_menu()

    if opc == "1":
        print("Iniciando partida...")
        print("1. Piedra | 2. Papel | 3. Tijera")
        jugador = input("Elige tu jugada (1-3): ")
        
        pc = Libreriappt.jugada_computadora()

        if pc == "1":
            print("La computadora eligió: Piedra")
        elif pc == "2":
            print("La computadora eligió: Papel")
        else:
            print("La computadora eligió: Tijera")

        resultado = Libreriappt.evaluar_ganador(jugador, pc)

        if resultado == "empate":
            print("Empate")
            empates = empates + 1
        elif resultado == "ganaste":
            print("Ganaste la ronda")
            victorias = victorias + 1
        elif resultado == "perdiste":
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
        print("Gracias por jugar")
    else:
        print("Opción inválida.")
