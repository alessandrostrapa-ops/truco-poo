import unittest
from mazo import Mazo
from carta import PALOS, VALORES

class TestMazo(unittest.TestCase):
    def setUp(self):
        """Crear un nuevo mazo para cada test"""
        self.mazo = Mazo()

    def test_creacion_mazo(self):
        """Verificar que el mazo se crea con todas las cartas correctas"""
        self.assertEqual(len(self.mazo.cartas), len(PALOS) * len(VALORES))
        # Verificar que están todas las combinaciones
        for palo in PALOS:
            for valor in VALORES:
                found = False
                for carta in self.mazo.cartas:
                    if carta.palo == palo and carta.valor == valor:
                        found = True
                        break
                self.assertTrue(found, f"No se encontró {valor} de {palo}")

    def test_mezclar(self):
        """Verificar que el mazo se mezcla (cambia el orden de las cartas)"""
        cartas_originales = self.mazo.cartas.copy()
        self.mazo.mezclar()
        # Al menos algunas cartas deberían estar en diferente posición
        diferentes = False
        for i in range(len(self.mazo.cartas)):
            if cartas_originales[i].palo != self.mazo.cartas[i].palo or \
               cartas_originales[i].valor != self.mazo.cartas[i].valor:
                diferentes = True
                break
        self.assertTrue(diferentes, "El mazo no fue mezclado")

    def test_dar_cartas(self):
        """Verificar que se dan la cantidad correcta de cartas y se remueven del mazo"""
        cartas_iniciales = len(self.mazo.cartas)
        cartas = self.mazo.dar(3)
        self.assertEqual(len(cartas), 3)
        self.assertEqual(len(self.mazo.cartas), cartas_iniciales - 3)

    def test_dar_cartas_mazo_vacio(self):
        """Verificar que se lanza excepción al intentar dar más cartas de las disponibles"""
        with self.assertRaises(RuntimeError):
            self.mazo.dar(41)  # El mazo solo tiene 40 cartas

if __name__ == '__main__':
    unittest.main()