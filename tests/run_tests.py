import unittest
import sys
import os

# Agregar el directorio padre al path para poder importar los módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Importar todos los tests
from test_carta import TestCarta
from test_mazo import TestMazo
from test_bot import TestBot
from test_partida import TestPartida
from test_envido import TestEnvido
from test_truco import TestTruco
from test_mano import TestMano
from test_ronda import TestRonda

def run_all_tests():
    # Crear el suite con todos los tests
    test_suite = unittest.TestSuite()
    
    # Agregar todas las clases de test
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestCarta))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestMazo))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestBot))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestPartida))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestEnvido))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestTruco))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestMano))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestRonda))
    
    # Ejecutar los tests
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(test_suite)

if __name__ == '__main__':
    run_all_tests()