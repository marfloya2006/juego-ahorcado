"""Reglas del juego, sin entrada ni salida por consola para poder probarlas."""

import random

from dibujos import MAX_ERRORES
from palabras import ALFABETO, CATEGORIAS

# Las palabras se guardan sin tildes; si el jugador escribe "á" se toma como "A".
SIN_TILDES = str.maketrans("ÁÉÍÓÚÜ", "AEIOUU")


def nueva_partida(categoria, palabra=None):
    if palabra is None:
        palabra = random.choice(CATEGORIAS[categoria])
    return {
        "categoria": categoria,
        "palabra": palabra,
        "acertadas": set(),
        "falladas": set(),
        "errores": 0,
    }


def normalizar(texto):
    return texto.strip().upper().translate(SIN_TILDES)


def jugar_turno(partida, intento):
    """Aplica un intento (una letra o la palabra completa) y devuelve qué pasó.

    Posibles resultados: "vacio", "invalido", "repetida", "acierto", "fallo",
    "palabra_correcta", "palabra_incorrecta".
    """
    intento = normalizar(intento)
    palabra = partida["palabra"]

    if not intento:
        return "vacio"
    for caracter in intento:
        if caracter not in ALFABETO:
            return "invalido"

    if len(intento) > 1:
        if intento == palabra:
            partida["acertadas"].update(palabra)
            return "palabra_correcta"
        partida["errores"] += 1
        return "palabra_incorrecta"

    if intento in partida["acertadas"] or intento in partida["falladas"]:
        return "repetida"
    if intento in palabra:
        partida["acertadas"].add(intento)
        return "acierto"

    partida["falladas"].add(intento)
    partida["errores"] += 1
    return "fallo"


def progreso(partida):
    letras = []
    for letra in partida["palabra"]:
        if letra in partida["acertadas"]:
            letras.append(letra)
        else:
            letras.append("_")
    return " ".join(letras)


def gano(partida):
    for letra in partida["palabra"]:
        if letra not in partida["acertadas"]:
            return False
    return True


def perdio(partida):
    return partida["errores"] >= MAX_ERRORES


def intentos_restantes(partida):
    return MAX_ERRORES - partida["errores"]
