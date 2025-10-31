from typing import List
from carta import Carta, PALOS, VALORES
import random

class Mazo:
    def __init__(self):
        self.cartas: List[Carta] = [Carta(p, v) for p in PALOS for v in VALORES]

    def mezclar(self):
        random.shuffle(self.cartas)

    def dar(self, n: int) -> List[Carta]:
        nuevos = []
        for _ in range(n):
            if not self.cartas:
                raise RuntimeError("Mazo vacío") #no hace falta en este caso
            nuevos.append(self.cartas.pop())
        return nuevos
