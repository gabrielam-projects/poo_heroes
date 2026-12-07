import unittest
from mision import Mision
from partida import Partida
from personajes import Batman, Joker, GreenGoblin
from retos import RetoSecuencia
from reto_ruta_corta import RetoRutaCorta
from nivel_dificultad import NivelDificultad

class TestIntegracionMVP(unittest.TestCase):
    def test_secuencia_y_recompensa_una_sola_vez(self):
        reto = RetoSecuencia(NivelDificultad.FACIL)
        mision = Joker().plantear_mision("secuencia", reto)
        partida, heroe = Partida(), Batman()
        partida.agregar_mision(mision)
        self.assertTrue(heroe.resolver_mision(mision, "9"))
        self.assertTrue(heroe.acreditar_recompensa(mision))
        self.assertFalse(partida.acreditar_recompensa(heroe, mision))
        self.assertEqual((heroe.consultar_saldo(), partida.recompensas_globales), (110, 10))
        with self.assertRaises(RuntimeError):
            reto.dificultad = NivelDificultad.DIFICIL
        with self.assertRaises(RuntimeError):
            reto.generar_problema()
        self.assertEqual(reto.dificultad, NivelDificultad.MEDIO)
        self.assertTrue(reto.evaluar_respuesta("9"))

    def test_ruta_con_obstaculo_y_recompensa(self):
        reto = RetoRutaCorta("A", "D")
        mision = GreenGoblin().plantear_mision("ruta", reto)
        partida, heroe = Partida(), Batman()
        partida.agregar_mision(mision)
        self.assertEqual(reto.costo_minimo(), 6)
        self.assertTrue(heroe.resolver_mision(mision, "A-B-D"))
        self.assertTrue(partida.acreditar_recompensa(heroe, mision))
        self.assertFalse(heroe.acreditar_recompensa(mision))
        self.assertEqual((heroe.consultar_saldo(), partida.recompensas_globales), (110, 10))
        grafo = reto.copiar_grafo()
        self.assertFalse(GreenGoblin("A", "B").aplicar(reto))
        self.assertEqual(reto.copiar_grafo(), grafo)

    def test_mision_bloqueada_no_cambia_ni_paga(self):
        reto = RetoSecuencia(NivelDificultad.FACIL)
        mision = Mision("bloqueada", reto)
        partida, heroe = Partida(), Batman()
        partida.agregar_mision(mision)
        for _ in range(3):
            self.assertFalse(mision.procesar_intento("mal"))
        with self.assertRaises(RuntimeError):
            reto.dificultad = NivelDificultad.MEDIO
        self.assertFalse(mision.procesar_intento("6"))
        self.assertFalse(heroe.acreditar_recompensa(mision))
        self.assertFalse(mision.aplicar_dificultad(None))
        self.assertEqual((heroe.consultar_saldo(), partida.recompensas_globales), (100, 0))
