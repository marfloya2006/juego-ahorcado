import random

import ahorcado
from dibujos import ETAPAS, MAX_ERRORES
from palabras import CATEGORIAS

MENU = """
========= JUEGO DEL AHORCADO =========
1. Jugar
2. Instrucciones
3. Ver marcador
0. Salir
"""

INSTRUCCIONES = f"""
- Se elige una palabra secreta de la categoría que escojas.
- En cada turno escribe una letra. Si está en la palabra, se descubre.
- Si no está, se dibuja una parte del ahorcado. Tienes {MAX_ERRORES} errores.
- También puedes escribir la palabra completa: si fallas, cuenta como error.
- Repetir una letra no resta intentos.
- Ganas al descubrir la palabra; cada intento que te sobre suma 10 puntos.
"""

MENSAJES = {
    "vacio": "Escribe una letra.",
    "invalido": "Solo se permiten letras (A-Z y Ñ).",
    "repetida": "Ya usaste esa letra.",
    "acierto": "¡Bien! La letra está en la palabra.",
    "fallo": "Esa letra no está.",
    "palabra_incorrecta": "Esa no es la palabra.",
}


def elegir_categoria():
    nombres = list(CATEGORIAS)
    print("\nCategorías:")
    for numero, nombre in enumerate(nombres, start=1):
        print(f"  {numero}. {nombre}")
    print(f"  {len(nombres) + 1}. Al azar")

    while True:
        opcion = input("Elige una categoría: ").strip()
        if opcion.isdigit() and 1 <= int(opcion) <= len(nombres) + 1:
            break
        print("  Opción no válida.")

    numero = int(opcion)
    if numero == len(nombres) + 1:
        return random.choice(nombres)
    return nombres[numero - 1]


def mostrar_tablero(partida):
    print(ETAPAS[partida["errores"]])
    print(f"\nCategoría: {partida['categoria']}")
    print(f"Palabra:   {ahorcado.progreso(partida)}")
    falladas = ", ".join(sorted(partida["falladas"])) or "-"
    print(f"Fallidas:  {falladas}")
    print(f"Intentos restantes: {ahorcado.intentos_restantes(partida)}")


def jugar(marcador):
    partida = ahorcado.nueva_partida(elegir_categoria())

    while not ahorcado.gano(partida) and not ahorcado.perdio(partida):
        mostrar_tablero(partida)
        resultado = ahorcado.jugar_turno(partida, input("\nLetra o palabra: "))
        if resultado in MENSAJES:
            print(f"  {MENSAJES[resultado]}")

    mostrar_tablero(partida)
    if ahorcado.gano(partida):
        puntos = ahorcado.intentos_restantes(partida) * 10
        marcador["ganadas"] += 1
        marcador["puntos"] += puntos
        print(f"\n¡Ganaste! La palabra era {partida['palabra']}. +{puntos} puntos.")
    else:
        marcador["perdidas"] += 1
        print(f"\nPerdiste. La palabra era {partida['palabra']}.")


def mostrar_marcador(marcador):
    print(f"\n  Ganadas:  {marcador['ganadas']}")
    print(f"  Perdidas: {marcador['perdidas']}")
    print(f"  Puntos:   {marcador['puntos']}")


def main():
    marcador = {"ganadas": 0, "perdidas": 0, "puntos": 0}

    while True:
        print(MENU)
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            jugar(marcador)
        elif opcion == "2":
            print(INSTRUCCIONES)
        elif opcion == "3":
            mostrar_marcador(marcador)
        elif opcion == "0":
            mostrar_marcador(marcador)
            print("\n¡Gracias por jugar!")
            break
        else:
            print("  Opción no válida.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nJuego cerrado.")
