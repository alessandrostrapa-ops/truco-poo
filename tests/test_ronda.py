import unittest
from ronda import Ronda
from jugador import Bot
from carta import Carta


class TestRonda(unittest.TestCase):
    def setUp(self):
        """Crear jugadores para cada test"""
        self.j1 = Bot("J1")
        self.j2 = Bot("J2")

    def test_gana_por_dos_rondas(self):
        """Verificar que ganar 2 rondas termina el juego"""
        # J1 tiene cartas más fuertes
        self.j1.mano = [
            Carta("espadas", 1),  # más fuerte del mazo
            Carta("basto", 1),    # segunda más fuerte
            Carta("oro", 7),      # otra carta fuerte
        ]
        self.j2.mano = [
            Carta("copa", 4),
            Carta("oro", 5),
            Carta("basto", 6)
        ]

        ronda = Ronda(self.j1, self.j1, self.j2)
        ganador = ronda.jugar_ronda()

        self.assertEqual(ganador, self.j1, "J1 debe ganar por tener mejores cartas")
        self.assertEqual(ronda.victorias[self.j1], 2, "J1 debe ganar exactamente 2 rondas")

    def test_parda_la_mejor(self):
        """Verificar regla de 'parda la mejor' cuando primera es empate"""
        # Primera ronda: empate con cartas del mismo valor (no buenas)
        self.j1.mano = [
            Carta("copa", 4),     # empata primera
            Carta("espadas", 1),  # gana segunda con la mejor
            Carta("oro", 7),      # no se usa
        ]
        self.j2.mano = [
            Carta("oro", 4),      # empata primera
            Carta("copa", 12),    # pierde segunda
            Carta("basto", 6),    # no se usa
        ]

        ronda = Ronda(self.j1, self.j1, self.j2)
        ganador = ronda.jugar_ronda()

        self.assertTrue(ronda.primera_empatada, "Primera ronda debe quedar marcada como empatada")
        self.assertEqual(ganador, self.j1, "J1 debe ganar por tener mejor carta en segunda")

    def test_empate_segundo_desempate_por_mas_victorias(self):
        """Si hay empate en segunda ronda, gana quien tenga más victorias"""
        self.j1.mano = [
            Carta("espadas", 1),  # gana primera
            Carta("copa", 4),     # empata segunda
            Carta("oro", 7),      # no se usa
        ]
        self.j2.mano = [
            Carta("copa", 12),    # pierde primera
            Carta("oro", 4),      # empata segunda
            Carta("basto", 6),    # no se usa
        ]

        ronda = Ronda(self.j1, self.j1, self.j2)
        ganador = ronda.jugar_ronda()

        self.assertEqual(ganador, self.j1, "J1 debe ganar por tener más victorias")
        self.assertEqual(ronda.victorias[self.j1], 2, "J1 debe tener 2 victorias")

    def test_empate_tercera_resuelve_por_primera(self):
        """Si hay empate en tercera, gana quien ganó la primera"""
        self.j1.mano = [
            Carta("espadas", 1),  # gana primera
            Carta("copa", 4),     # pierde segunda
            Carta("oro", 4),      # empata tercera
        ]
        self.j2.mano = [
            Carta("copa", 12),    # pierde primera
            Carta("basto", 1),    # gana segunda
            Carta("basto", 4),    # empata tercera
        ]

        ronda = Ronda(self.j1, self.j1, self.j2)
        ganador = ronda.jugar_ronda()

        self.assertEqual(ganador, self.j1, "J1 debe ganar por haber ganado primera")
        self.assertEqual(ronda.ganador_primera, self.j1, "J1 debe estar registrado como ganador primera")


if __name__ == '__main__':
    unittest.main()