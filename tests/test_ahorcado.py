import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import ahorcado
from dibujos import ETAPAS, MAX_ERRORES
from palabras import ALFABETO, CATEGORIAS


class PruebasAhorcado(unittest.TestCase):
    def setUp(self):
        self.partida = ahorcado.nueva_partida("Frutas", "PAPAYA")

    def test_acierto_descubre_todas_las_apariciones(self):
        self.assertEqual(ahorcado.jugar_turno(self.partida, "a"), "acierto")
        self.assertEqual(ahorcado.progreso(self.partida), "_ A _ A _ A")

    def test_fallo_suma_error(self):
        self.assertEqual(ahorcado.jugar_turno(self.partida, "z"), "fallo")
        self.assertEqual(self.partida["errores"], 1)

    def test_letra_repetida_no_resta_intentos(self):
        ahorcado.jugar_turno(self.partida, "z")
        self.assertEqual(ahorcado.jugar_turno(self.partida, "Z"), "repetida")
        self.assertEqual(self.partida["errores"], 1)

    def test_vocal_con_tilde_cuenta_como_sin_tilde(self):
        self.assertEqual(ahorcado.jugar_turno(self.partida, "á"), "acierto")

    def test_entradas_invalidas_no_cuentan(self):
        for intento in ["", "   ", "3", "p4", "?"]:
            resultado = ahorcado.jugar_turno(self.partida, intento)
            self.assertIn(resultado, ("vacio", "invalido"))
        self.assertEqual(self.partida["errores"], 0)

    def test_palabra_completa_correcta_gana(self):
        self.assertEqual(ahorcado.jugar_turno(self.partida, "papaya"), "palabra_correcta")
        self.assertTrue(ahorcado.gano(self.partida))

    def test_palabra_completa_incorrecta_suma_error(self):
        self.assertEqual(ahorcado.jugar_turno(self.partida, "papa"), "palabra_incorrecta")
        self.assertEqual(self.partida["errores"], 1)

    def test_gana_al_descubrir_todas_las_letras(self):
        for letra in "PAY":
            ahorcado.jugar_turno(self.partida, letra)
        self.assertTrue(ahorcado.gano(self.partida))
        self.assertFalse(ahorcado.perdio(self.partida))

    def test_pierde_al_agotar_intentos(self):
        for letra in "BCDEFG"[:MAX_ERRORES]:
            ahorcado.jugar_turno(self.partida, letra)
        self.assertTrue(ahorcado.perdio(self.partida))
        self.assertEqual(ahorcado.intentos_restantes(self.partida), 0)

    def test_palabra_con_enie(self):
        partida = ahorcado.nueva_partida("Frutas", "PIÑA")
        self.assertEqual(ahorcado.jugar_turno(partida, "ñ"), "acierto")

    def test_hay_un_dibujo_por_cada_error(self):
        self.assertEqual(len(ETAPAS), MAX_ERRORES + 1)

    def test_todas_las_palabras_usan_letras_validas(self):
        for palabras in CATEGORIAS.values():
            for palabra in palabras:
                self.assertTrue(all(letra in ALFABETO for letra in palabra), palabra)

    def test_palabra_al_azar_es_de_la_categoria(self):
        partida = ahorcado.nueva_partida("Animales")
        self.assertIn(partida["palabra"], CATEGORIAS["Animales"])


if __name__ == "__main__":
    unittest.main()
