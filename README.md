# PiedraPapelTijeraDavidM
# Juego de Piedra, Papel o Tijera en Python

## Descripción del Proyecto
Este proyecto consiste en el desarrollo del clásico juego **Piedra, Papel o Tijera** en consola, donde el usuario compite contra la computadora. El programa cuenta con un menú interactivo para jugar varias rondas, consultar las reglas, revisar el marcador de victorias/derrotas y salir cuando el jugador lo desee.

## Objetivo del Proyecto
Aplicar los fundamentos de la lógica de programación, estructuras de control y programación modular en Python para desarrollar un juego interactivo, limpio y escalable en consola.

## Herramientas y Entorno de Desarrollo
* **Lenguaje de programación:** Python 3
* **Editor de código (IDE):** Visual Studio Code (VS Code)
* **Control de versiones:** Git y GitHub

## Librerías Utilizadas
* **`random` (Librería estándar de Python):** Se utiliza esta librería nativa mediante la función `random.randint(1, 3)` para que la computadora elija su jugada (Piedra, Papel o Tijera) de forma totalmente aleatoria en cada ronda, evitando que el resultado sea predecible. No requiere instalación externa.
* **`Libreriappt` (Librería creada por mí):** Se utiliza esta librería creada por mi que me va a ayudar a importar partes repetitivas del código para no tener que ingresarlas manualmente cada que se necesite, como el menú, evaluación de jugadas y las jugadas de la computadora.

## Estructura del Repositorio
* `1_diagrama_menu.png`: Diagrama de flujo que representa la lógica condicional del menú principal (`if / elif / else`).
* `2_diagrama_logica_juego.png`: Diagrama de flujo que detalla el inicio y jugadas de la ronda.
* `3_diagrama_logica_juego.png`: Diagrama de flujo que detalla la evaluación de quién gana cada ronda.
* `diagramaflujoLibreriappt.png`: Diagrama de flujo detallando la librería y sus respectivas funciones.
* `diagramaarquitecturaRelacion.png`: Diagrama de arquitectura indicando la unión entre la librería y el juego mediante el código.
* `diagramaflujojuegoconFunciones.png`: Diagrama de flujo indicando la unión entre la librería y el juego.
* `Libreriappt.py`: Librería propia con las funciones modulares del juego.
* `Piedra-papel-tijera.py`: Código fuente principal del programa en Python.


## Funcionalidades Principales
* **Menú interactivo continuo:** Permite jugar múltiples rondas sin reiniciar el programa mediante un bucle `while`.
* **Sistema de jugadas aleatorias:** Genera decisiones impredecibles por parte de la computadora usando `random.randint(1, 3)`.
* **Arquitectura modular:** Separa la lógica de negocio (`Libreriappt.py`) de la interfaz de consola (`Piedra-papel-tijera.py`) mediante funciones con `def` y `return`.
* **Marcador en tiempo real y validación:** Contabiliza victorias, derrotas y empates, controlando entradas inválidas del usuario.

## Autor
Proyecto Integrador

## Autor y Fecha
* **Integrante:** David Mantilla – Estudiante de Ingeniería en Sistemas de Información
* **Fecha:** 13 Diciembre, 2026
