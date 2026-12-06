import random

victorias = 0
derrotas = 0
empates = 0

print("=========== BIENVENIDO A PIEDRA, PAPEL O TIJERA ===========")
print("1. Jugar")
print("2. Ver reglas")
print("3. Resultados finales")
print("4. Salir")

opc = input("Elige una opción (1-4): ")

if opc == "1":
    print("Iniciando partida")
elif opc == "2":
    print("Reglas: Piedra gana a Tijera, Tijera gana a Papel y Papel gana a Piedra.")
elif opc == "3":
    print(f"Marcador -> Victorias: {victorias} | Derrotas: {derrotas} | Empates: {empates}")
elif opc == "4":
    print("¡Gracias por jugar!")
else:
    print("Opción inválida.")
