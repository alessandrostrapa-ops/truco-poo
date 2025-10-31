import unittest
from mano import Mano
from jugador import Bot
from carta import PALOS, VALORES


class TestMano(unittest.TestCase):
    def setUp(self):
        """Crear jugadores y mano para cada test"""
        self.j1 = Bot("J1")
        self.j2 = Bot("J2")
        self.mano = Mano(self.j1, self.j2)

    def test_repartir_da_3_cartas_a_cada_jugador(self):
        """Verificar que cada jugador recibe exactamente 3 cartas"""
        self.mano.repartir()
        self.assertEqual(len(self.j1.mano), 3, "J1 debe tener 3 cartas")
        self.assertEqual(len(self.j2.mano), 3, "J2 debe tener 3 cartas")
        # 40 cartas iniciales - 6 repartidas = 34 en mazo
        self.assertEqual(len(self.mano.mazo.cartas), 34, "Deben quedar 34 cartas en el mazo")

    def test_repartir_cartas_distintas(self):
        """Verificar que no se repiten cartas entre jugadores"""
        self.mano.repartir()
        
        # Convertir cartas a tuplas (palo, valor) para comparar
        cartas_j1 = {(c.palo, c.valor) for c in self.j1.mano}
        cartas_j2 = {(c.palo, c.valor) for c in self.j2.mano}
        
        # Verificar que no hay cartas repetidas
        self.assertEqual(len(cartas_j1), 3, "J1 debe tener 3 cartas distintas")
        self.assertEqual(len(cartas_j2), 3, "J2 debe tener 3 cartas distintas")
        self.assertEqual(len(cartas_j1 & cartas_j2), 0, "No debe haber cartas repetidas entre jugadores")


if __name__ == '__main__':
    unittest.main()