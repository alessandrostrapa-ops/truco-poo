import unittest
from envido import Envido
from jugador import Bot, Humano
from carta import Carta


class TestEnvido(unittest.TestCase):
    def test_resolver_envido_gana_j1(self):
        """Resolver envido directamente y verificar asignación de puntos"""
        humano = Humano("TestHumano")
        bot = Bot("TestBot")

        humano.mano = [Carta("oro", 6), Carta("oro", 4), Carta("espadas", 7)]
        bot.mano = [Carta("copa", 5), Carta("copa", 4), Carta("espadas", 2)]

        en = Envido(humano, bot, humano)
        puntos = en._resolver_envido(humano, bot, puntos=2)

        self.assertEqual(puntos, 2)
        self.assertEqual(humano.puntos, 2)
        self.assertEqual(bot.puntos, 0)

    def test_jugar_envido_mano_canta(self):
        """Probar que cuando el jugador mano (Bot) canta envido se procesa correctamente"""
        b1 = Bot("B1")
        b2 = Bot("B2")

        # b1 tiene envido mayor y debería cantar/aceptar
        b1.mano = [Carta("oro", 6), Carta("oro", 4), Carta("espadas", 7)]  # 30
        # Ajuste: evitar que el oponente cante REAL ENVIDO (29+) — usar distintos palos
        # Darle un valor de envido entre 26 y 28 para que acepte (pero no 29)
        b2.mano = [Carta("copa", 4), Carta("copa", 2), Carta("espadas", 2)]  # 26

        en = Envido(b1, b2, b1)
        puntos = en.jugar_envido()

        self.assertEqual(puntos, en.ENVIDO_VAL)
        self.assertEqual(b1.puntos, en.ENVIDO_VAL)
        self.assertEqual(b2.puntos, 0)


if __name__ == '__main__':
    unittest.main()
