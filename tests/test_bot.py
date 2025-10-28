import unittest
from jugador import Bot
from carta import Carta

class TestBot(unittest.TestCase):
    def setUp(self):
        """Crear un nuevo bot para cada test"""
        self.bot = Bot("TestBot")

    def test_decision_envido(self):
        """Probar las decisiones del bot para el envido"""
        # Caso 1: Bot con 25 puntos de envido (debe rechazar)
        self.bot.mano = [
            Carta("oro", 5),
            Carta("espadas", 3),
            Carta("copa", 7)
        ]
        self.assertFalse(self.bot.conviene_envido())
        self.assertFalse(self.bot.responder_envido(2))

        # Caso 2: Bot con 26 puntos de envido (debe aceptar envido pero rechazar real)
        self.bot.mano = [
            Carta("oro", 6),
            Carta("oro", 10),
            Carta("espadas", 7)
        ]
        self.assertTrue(self.bot.conviene_envido())
        self.assertTrue(self.bot.responder_envido(2))
        self.assertFalse(self.bot.responder_envido(3))  # real envido

        # Caso 3: Bot con 29 puntos (debe aceptar ambos)
        self.bot.mano = [
            Carta("oro", 7),
            Carta("oro", 6),
            Carta("espadas", 1)
        ]
        self.assertTrue(self.bot.conviene_envido())
        self.assertTrue(self.bot.conviene_real_envido())
        self.assertTrue(self.bot.responder_envido(3))

    def test_decision_truco(self):
        """Probar las decisiones del bot para el truco"""
        # Bot con dos cartas buenas
        self.bot.mano = [
            Carta("espadas", 1),  # buena
            Carta("oro", 3),      # buena
            Carta("copa", 7)      # no buena
        ]
        self.assertTrue(self.bot.conviene_truco())

        # Bot con una sola carta buena
        self.bot.mano = [
            Carta("espadas", 1),  # buena
            Carta("copa", 4),     # no buena
            Carta("copa", 7)      # no buena
        ]
        self.assertFalse(self.bot.conviene_truco())

    def test_tiene_carta_fuerte(self):
        """Probar la detección de cartas especiales"""
        # Con 1 de espadas
        self.bot.mano = [
            Carta("espadas", 1),
            Carta("copa", 4),
            Carta("oro", 5)
        ]
        self.assertTrue(self.bot.tiene_carta_fuerte())

        # Con 7 de oro
        self.bot.mano = [
            Carta("copa", 1),
            Carta("oro", 7),
            Carta("oro", 5)
        ]
        self.assertTrue(self.bot.tiene_carta_fuerte())

        # Sin cartas especiales
        self.bot.mano = [
            Carta("copa", 1),
            Carta("copa", 7),
            Carta("oro", 5)
        ]
        self.assertFalse(self.bot.tiene_carta_fuerte())

if __name__ == '__main__':
    unittest.main()