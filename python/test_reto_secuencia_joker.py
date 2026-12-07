import unittest

from personajes import Joker
from retos import RetoSecuencia
from nivel_dificultad import NivelDificultad

class TestRetoSecuenciaJoker(unittest.TestCase):

    def setUp(self):
        self.joker = Joker()

    def test_cambio_directo_sincroniza_problema_y_respuesta(self):
        reto = RetoSecuencia(NivelDificultad.FACIL)
        reto.dificultad = NivelDificultad.MEDIO
        self.assertEqual(reto.obtener_secuencia_incompleta(), [3, 6, None, 12, 15])
        self.assertTrue(reto.evaluar_respuesta("9"))
        self.assertFalse(reto.evaluar_respuesta("6"))
        reto.dificultad = NivelDificultad.DIFICIL
        self.assertTrue(reto.evaluar_respuesta("20"))
        self.assertFalse(reto.evaluar_respuesta("9"))
        with self.assertRaises(ValueError):
            reto.dificultad = None
        self.assertEqual(reto.dificultad, NivelDificultad.DIFICIL)
        self.assertTrue(reto.evaluar_respuesta("20"))

    def test_joker_cambia_facil_a_medio(self):

        reto = RetoSecuencia(NivelDificultad.FACIL)

        mision = self.joker.plantear_mision("1", reto)

        self.assertEqual(
            reto.dificultad,
            NivelDificultad.MEDIO
        )

        self.assertEqual(
            reto.obtener_secuencia_incompleta(),
            [3, 6, None, 12, 15]
        )

        self.assertTrue(reto.evaluar_respuesta("9"))
        self.assertFalse(reto.evaluar_respuesta("6"))

    def test_joker_cambia_medio_a_dificil(self):

        reto = RetoSecuencia(NivelDificultad.MEDIO)

        mision = self.joker.plantear_mision("2", reto)

        self.assertEqual(
            reto.dificultad,
            NivelDificultad.DIFICIL
        )

        self.assertEqual(
            reto.obtener_secuencia_incompleta(),
            [2, 6, 12, None, 30]
        )

        self.assertTrue(reto.evaluar_respuesta("20"))
        self.assertFalse(reto.evaluar_respuesta("9"))


if __name__ == "__main__":
    unittest.main()
