PALOS = ["espadas", "basto", "oro", "copa"]
VALORES = [1, 2, 3, 4, 5, 6, 7, 10, 11, 12]

class Carta:
    def __init__(self, palo: str, valor: int):
        self.palo = palo
        self.valor = valor

    def envido_value(self) -> int:
        return 0 if self.valor >= 10 else self.valor

    def es_buena_truco(self) -> bool:
        if self.valor in {2, 3}:
            return True
        buenas = {(7, "oro"), (7, "espadas"), (1, "espadas"), (1, "basto")}
        return (self.valor, self.palo) in buenas

    def __repr__(self):
        # Representación legible usada por str() y repr()
        return f"{self.valor} de {self.palo}"

    def __str__(self):
        return self.__repr__()

