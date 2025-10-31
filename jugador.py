from typing import List
from carta import Carta

class Jugador:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.puntos = 0
        self.mano: List[Carta] = []
        self.es_mano: bool = False

    def recibir_cartas(self, cartas: List[Carta]):
        self.mano = cartas

    def mostrar_mano(self) -> str:
        return ", ".join(map(str, self.mano))

    def calcular_valor_envido(self) -> int:
        mejor = 0
        n = len(self.mano)
        for i in range(n):
            for j in range(i + 1, n):
                c1, c2 = self.mano[i], self.mano[j]
                if c1.palo == c2.palo:
                    s = c1.envido_value() + c2.envido_value() + 20
                    if s > mejor:
                        mejor = s
        if mejor == 0:
            mejor = max(c.envido_value() for c in self.mano)
        return mejor

    def cantar_envido(self) -> bool:
        return False

    def responder_envido(self, oferta_valor: int) -> bool:
        return False

    def cantar_truco(self) -> bool:
        return False

    def responder_truco(self, oferta: str = "truco") -> bool:
        return False

class Bot(Jugador):
    def conviene_envido(self) -> bool:
        # canta/acepta envido si tiene 26 o más puntos de envido
        return self.calcular_valor_envido() >= 26

    def conviene_real_envido(self) -> bool:
        # canta/acepta real envido si tiene 29 o más puntos de envido
        return self.calcular_valor_envido() >= 29

    def conviene_truco(self) -> bool:
        buenas = sum(1 for c in self.mano if c.es_buena_truco())
        return buenas >= 2

    def cantar_envido(self) -> bool:
        return self.conviene_envido()

    def cantar_real_envido(self) -> bool:
        return self.conviene_real_envido()

    def responder_envido(self, oferta_valor: int) -> bool:
        # si la oferta es real envido (>=3), solo acepta si conviene real envido
        if oferta_valor >= 3:
            return self.conviene_real_envido()
        return self.conviene_envido()

    def cantar_truco(self) -> bool:
        return self.conviene_truco()

    def responder_truco(self, oferta: str = "truco") -> bool:
        # El bot solo acepta truco si le conviene, pero no vuelve a cantar truco
        if oferta == "truco":
            return self.conviene_truco()
        elif oferta == "retruco":
            # Acepta retruco si tiene carta fuerte
            return self.tiene_carta_fuerte()
        elif oferta == "vale cuatro":
            # Solo acepta vale cuatro si tiene 1 de espadas o 1 de basto
            for c in self.mano:
                if c.valor == 1 and c.palo in ("espadas", "basto"):
                    return True
            return False
        return False

    def tiene_carta_fuerte(self) -> bool: # true si tiene 1 espadas, 1 basto, 7 espadas o 7 oro 
        for c in self.mano: 
            if (c.valor == 1 and c.palo in ("espadas", "basto")) or (c.valor == 7 and c.palo in ("espadas", "oro")): 
                return True 
        return False

    def cantar_retruco_o_vale4(self, actual_valor: int) -> int:
        if self.tiene_carta_fuerte():
            if actual_valor == 2:
                return 3  # cantar retruco
            if actual_valor == 3:
                return 4  # cantar vale 4
        return 0

class Humano(Jugador):
    def _ask_si_no(self, prompt: str) -> bool:
        while True:
            respuesta = input(f"{prompt} (s/n): ").strip().lower()
            if respuesta in ('s', 'n'):
                return respuesta == 's'
            print("Opción inválida. Ingresá 's' o 'n'.")

    def cantar_envido(self) -> bool:
        return self._ask_si_no(f"{self.nombre}, ¿querés cantar ENVIDO?")

    def cantar_truco(self) -> bool:
        return self._ask_si_no(f"{self.nombre}, ¿querés cantar TRUCO?")

    def responder_envido(self, oferta_valor: int) -> bool:
        return self._ask_si_no(f"{self.nombre}, te ofrecieron envido por {oferta_valor} puntos. ¿Aceptás?")

    def responder_truco(self, oferta: str) -> bool:
        return self._ask_si_no(f"{self.nombre}, te ofrecieron {oferta}. ¿Aceptás?")

    def cantar_retruco_o_vale4(self, actual_valor: int) -> int:
        if actual_valor == 2:
            if self._ask_si_no(f"{self.nombre}, ¿querés cantar RETRUCO?"):
                return 3
            return 0
        if actual_valor == 3:
            if self._ask_si_no(f"{self.nombre}, ¿querés cantar VALE CUATRO?"):
                return 4
            return 0
        return 0
