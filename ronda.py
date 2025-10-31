import random
from ranking_truco import comparar_cartas
from jugador import Jugador, Humano, Bot

class Ronda:
    """
    Se encarga de gestionar quién empieza, las jugadas, los empates
    y determinar el ganador de la ronda.
    """

    def __init__(self, jugador_mano: Jugador, j1: Jugador, j2: Jugador):
        self.jugador_mano_actual = jugador_mano
        self.j1 = j1
        self.j2 = j2
        self.victorias = {j1: 0, j2: 0}
        self.ganador_primera = None
        self.primera_empatada = False
        self.nombres_rondas = ["Primera", "Segunda", "Tercera"]

    def otro(self, jugador: Jugador) -> Jugador:
        return self.j1 if jugador is self.j2 else self.j2

    def _pedir_carta(self, jugador: Jugador, mano_jugador: list):
        """
        Pide o elige una carta según si el jugador es humano o bot. Devuelve la carta jugada
        """
        if isinstance(jugador, Humano):
            while True:
                print("Tus cartas:")
                for idx, carta in enumerate(mano_jugador):
                    print(f"  [{idx}] {carta}")
                try:
                    idx = int(input("Elegí la carta a jugar: "))
                    if 0 <= idx < len(mano_jugador):
                        return mano_jugador.pop(idx)
                    else:
                        print("Índice fuera de rango.")
                except ValueError:
                    print("Debes ingresar un número válido.")
        else:
            return mano_jugador.pop(0)

    def jugar_ronda(self):
        """
        Ejecuta las rondas (primera, segunda, tercera). Devuelve el Jugador que gana la ronda completa
        """
        print("\n=== JUGAR RONDAS ===")

        mano_j1 = self.j1.mano.copy()
        mano_j2 = self.j2.mano.copy()
        empieza = self.jugador_mano_actual

        for nro_ronda in range(3):
            print(f"\n--- {self.nombres_rondas[nro_ronda]} ---")
            print(f"Empieza {empieza.nombre}.")
            otro = self.otro(empieza)

            mano_empieza = mano_j1 if empieza is self.j1 else mano_j2
            mano_otro = mano_j1 if otro is self.j1 else mano_j2

            # si el que empieza es Bot, muestra su carta primero
            if isinstance(empieza, Bot):
                c1 = self._pedir_carta(empieza, mano_empieza)
                print(f"{empieza.nombre} juega {c1}")
                c2 = self._pedir_carta(otro, mano_otro)
                print(f"{otro.nombre} juega {c2}")
            else:
                c1 = self._pedir_carta(empieza, mano_empieza)
                print(f"{empieza.nombre} juega {c1}")
                c2 = self._pedir_carta(otro, mano_otro)
                print(f"{otro.nombre} juega {c2}")

            # Comparar cartas
            cmp = comparar_cartas(c1, c2)

            misma_cifra = c1.valor == c2.valor
            son_buenas = c1.es_buena_truco() or c2.es_buena_truco()
            res = 0 if (misma_cifra and not son_buenas) else cmp

            # Determinar ganador de la ronda
            if res == 1:
                ganador = empieza
            elif res == -1:
                ganador = otro
            else:
                ganador = self._resolver_empate(nro_ronda, c1, c2)

            # Registrar resultado
            if ganador:
                print(f"{ganador.nombre} gana la {self.nombres_rondas[nro_ronda]} ronda.")
                self.victorias[ganador] += 1
                empieza = ganador
                if nro_ronda == 0:
                    self.ganador_primera = ganador
                if self.primera_empatada and nro_ronda == 1:
                    print(f"\n-- {ganador.nombre} gana la mano por 'parda la mejor'.")
                    return ganador
            else:
                print("-- Empate --")

            # Ver si alguien ya ganó 2 rondas
            for j in (self.j1, self.j2):
                if self.victorias[j] == 2:
                    print(f"\n-- {j.nombre} gana la ronda. --")
                    return j

        # Si se llega a 3 rondas sin ganador claro
        return self._resolver_final()

    def _resolver_empate(self, nro_ronda: int, c1, c2):
        if nro_ronda == 0:
            self.primera_empatada = True
            print("** Empate en la primera ronda ('parda la mejor' en la próxima).")
            return None
        elif self.victorias[self.j1] != self.victorias[self.j2]:
            ganador = self.j1 if self.victorias[self.j1] > self.victorias[self.j2] else self.j2
            print(f"** Empate: se adjudica a {ganador.nombre} por tener más rondas ganadas.")
            return ganador
        elif nro_ronda == 1 and self.primera_empatada:
            cmp = comparar_cartas(c1, c2)
            if cmp == 1:
                return self.j1 if c1 in self.j1.mano else self.j2
            elif cmp == -1:
                return self.j2 if c2 in self.j2.mano else self.j1
            else:
                print("** Empate absoluto: gana la mano inicial.")
                return self.jugador_mano_actual
        elif nro_ronda == 2 and self.victorias[self.j1] == self.victorias[self.j2] == 1:
            ganador = self.ganador_primera or self.jugador_mano_actual
            print(f"** Empate en la tercera: gana {ganador.nombre} por haber ganado la primera.")
            return ganador
        return None

    def _resolver_final(self):
        """Resuelve el ganador final tras tres rondas."""
        if self.victorias[self.j1] > self.victorias[self.j2]:
            ganador = self.j1
        elif self.victorias[self.j2] > self.victorias[self.j1]:
            ganador = self.j2
        else:
            ganador = self.ganador_primera or self.jugador_mano_actual
        print(f"\n-- {ganador.nombre} gana la ronda por desempate --")
        return ganador
