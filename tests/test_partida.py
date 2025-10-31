import unittest
from partida import Partida
from jugador import Bot, Humano
from carta import Carta

class TestPartida(unittest.TestCase):
    def setUp(self):
        """Crear una nueva partida para cada test"""
        self.humano = Humano("TestHumano")
        self.bot = Bot("TestBot")
        self.partida = Partida(self.humano, self.bot)

    def test_creacion_partida(self):
        """Verificar que la partida se crea correctamente"""
        self.assertEqual(self.partida.j1, self.humano)
        self.assertEqual(self.partida.j2, self.bot)
        self.assertEqual(self.partida.puntos_a, 30)
        self.assertIsNone(self.partida.jugador_mano_actual)

    def test_solo_humano_vs_bot(self):
        """Verificar que la partida solo permite humano vs bot"""
        with self.assertRaises(ValueError):
            Partida(Bot("Bot1"), Bot("Bot2"))
        with self.assertRaises(ValueError):
            Partida(Humano("H1"), Humano("H2"))

    def test_alternar_mano(self):
        """Verificar que la mano alterna correctamente"""
        self.partida.mano_actual = self.humano
        self.partida.alternar_mano()
        self.assertEqual(self.partida.jugador_mano_actual, self.bot)
        self.partida.alternar_mano()
        self.assertEqual(self.partida.jugador_mano_actual, self.humano)

    def test_resolver_envido(self):
        """Verificar que el envido se resuelve correctamente"""
        # Preparar situación: humano con 28, bot con 25
        self.humano.mano = [Carta("oro", 6), Carta("oro", 4), Carta("espadas", 7)]
        self.bot.mano = [Carta("copa", 5), Carta("copa", 4), Carta("espadas", 2)]
        
        # El humano es mano
        self.partida.mano_actual = self.humano
        self.partida._resolver_envido(self.humano, self.bot)
        # Verificar que ganó el humano y recibió 2 puntos
        self.assertEqual(self.humano.puntos, 2)
        self.assertEqual(self.bot.puntos, 0)

    def test_otro_jugador(self):
        """Verificar que el método _otro devuelve el jugador correcto"""
        self.assertEqual(self.partida._otro(self.humano), self.bot)
        self.assertEqual(self.partida._otro(self.bot), self.humano)

if __name__ == '__main__':
    unittest.main()