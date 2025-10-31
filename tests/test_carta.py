import unittest
from carta import Carta, VALORES, PALOS
class TestCarta(unittest.TestCase):
    def test_envido_value(self):
        """Prueba el cálculo del valor de envido para diferentes cartas"""
        # Cartas normales deben devolver su valor
        self.assertEqual(Carta("espadas", 7).envido_value(), 7)
        self.assertEqual(Carta("oro", 2).envido_value(), 2)
        
        # Cartas 10, 11, 12 deben devolver 0
        self.assertEqual(Carta("copa", 10).envido_value(), 0)
        self.assertEqual(Carta("basto", 11).envido_value(), 0)
        self.assertEqual(Carta("oro", 12).envido_value(), 0)

    def test_es_buena_truco(self):
        """Prueba la identificación de cartas buenas para el truco"""
        # Cartas que deben ser buenas
        self.assertTrue(Carta("espadas", 1).es_buena_truco())
        self.assertTrue(Carta("basto", 1).es_buena_truco())
        self.assertTrue(Carta("espadas", 7).es_buena_truco())
        self.assertTrue(Carta("oro", 7).es_buena_truco())
        self.assertTrue(Carta("oro", 2).es_buena_truco())
        self.assertTrue(Carta("oro", 3).es_buena_truco())

        # Cartas que no deben ser buenas
        self.assertFalse(Carta("copa", 1).es_buena_truco())
        self.assertFalse(Carta("copa", 7).es_buena_truco())
        self.assertFalse(Carta("basto", 6).es_buena_truco())
        self.assertFalse(Carta("espadas", 4).es_buena_truco())

    def test_repr(self):
        """Prueba la representación en string de las cartas"""
        carta = Carta("espadas", 1)
        self.assertEqual(str(carta), "1 de espadas")
        carta = Carta("oro", 12)
        self.assertEqual(str(carta), "12 de oro")

if __name__ == '__main__':
    unittest.main()