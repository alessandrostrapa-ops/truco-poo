from jugador import Jugador
from mazo import Mazo

class Mano:
    """Maneja repartir las cartas entre dos jugadores."""
    def __init__(self, jugador1: Jugador, jugador2: Jugador):
        self.j1 = jugador1
        self.j2 = jugador2
        self.mazo = Mazo()

    def repartir(self):
        self.mazo.mezclar()
        self.j1.recibir_cartas(self.mazo.dar(3))
        self.j2.recibir_cartas(self.mazo.dar(3))
