# Juego del Ahorcado

Juego de consola en Python. El jugador adivina una palabra secreta letra por letra
antes de que se complete el dibujo del ahorcado.

## Funcionalidades

- Menú principal: jugar, instrucciones, marcador y salir.
- Cuatro categorías de palabras (Animales, Frutas, Países, Informática) o una al azar.
- Dibujo del ahorcado en 7 etapas: 6 errores permitidos.
- Se puede adivinar letra por letra o escribir la palabra completa.
- Las letras repetidas, los números y los símbolos no restan intentos.
- Acepta la Ñ y toma las vocales con tilde como vocales normales.
- Marcador de la sesión: partidas ganadas, perdidas y puntos
  (10 puntos por cada intento que sobre al ganar).

## Entorno de desarrollo

- Python 3.10 o superior (solo biblioteca estándar, no hay que instalar paquetes)
- Visual Studio Code con la extensión Python
- Git y GitHub para el control de versiones

## Cómo ejecutarlo

```bash
python src/main.py
```

Pruebas:

```bash
python -m unittest discover -s tests -v
```

## Estructura

```
src/
  main.py       menú, lectura del teclado y pantalla del juego
  ahorcado.py   reglas: procesar turnos, saber si se ganó o perdió
  palabras.py   categorías y lista de palabras
  dibujos.py    etapas del dibujo del ahorcado
tests/
  test_ahorcado.py
docs/diagramas/
  diagramas-de-flujo.md
```

La lectura del teclado (`input()`) y lo que se muestra en pantalla (`print()`) están
en `main.py`. `ahorcado.py` solo tiene las reglas del juego; al no pedir datos por
teclado, sus funciones se pueden probar con `unittest`.

## Estructuras usadas

- **Condicionales**: opción del menú, validación de la categoría, entrada vacía o
  con símbolos, letra repetida, letra acertada o fallida, palabra completa correcta
  o incorrecta, partida ganada o perdida.
- **Bucles**: `while True` del menú; `while` de la partida hasta ganar o perder;
  `while` que repite la elección de categoría hasta que sea válida; `for` para
  armar la palabra con guiones, comprobar si se ganó y validar los caracteres.
