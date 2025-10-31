from typing import Optional
from jugador import Jugador, Bot, Humano
from mano import Mano
from envido import Envido
from truco import Truco
from ronda import Ronda
import random

class Partida:
    def __init__(self, jugador1: Jugador, jugador2: Jugador, puntos_a: int = 30):
        # Asegurar que la partida sea entre Humano y Bot (no dos bots ni dos humanos)
        if not ((isinstance(jugador1, Bot) and isinstance(jugador2, Humano))
                or (isinstance(jugador1, Humano) and isinstance(jugador2, Bot))):
            raise ValueError("La partida debe ser entre un Humano y un Bot")

        self.j1 = jugador1
        self.j2 = jugador2
        self.puntos_a = puntos_a
        self.jugador_mano_actual: Optional[Jugador] = None

        # Los valores por defecto de Truco/Envido se gestionan en truco.py y envido.py

    def elegir_mano_inicial(self):
        self.jugador_mano_actual = random.choice([self.j1, self.j2])

    def alternar_mano(self):
        self.jugador_mano_actual = self.j1 if self.jugador_mano_actual is self.j2 else self.j2

    # Compatibilidad con nombre antiguo 'mano_actual' usado en tests
    @property
    def mano_actual(self) -> Optional[Jugador]:
        return self.jugador_mano_actual

    @mano_actual.setter
    def mano_actual(self, value: Optional[Jugador]):
        self.jugador_mano_actual = value

    def otro(self, jugador: Jugador) -> Jugador:
        return self.j1 if jugador is self.j2 else self.j2

    # Compatibilidad con el método test seguido por el nombre _otro
    def _otro(self, jugador: Jugador) -> Jugador:
        return self.otro(jugador)

    def empezar_una_mano(self):
        # elegir o alternar quién es mano
        if self.jugador_mano_actual is None:
            self.elegir_mano_inicial()
        else:
            self.alternar_mano()

        # preparar la mano y repartir
        mano = Mano(self.j1, self.j2)
        mano.repartir()
        print("\n=== Nueva mano ===")
        print(f"\n{self.jugador_mano_actual.nombre} es mano.")
        
        # Mostrar solo las cartas del jugador humano
        if isinstance(self.j1, Humano):
            print(f"\nTus cartas: {self.j1.mostrar_mano()}")
            print(f"Cartas del Bot: ***")
        else:
            print(f"\nTus cartas: {self.j2.mostrar_mano()}")
            print(f"Cartas del Bot: ***")

        # ENVIDO
        puntos_envido = self.proceso_envido()

        # TRUCO
        jugador_mano = self.jugador_mano_actual
        otro = self.otro(jugador_mano)

        jugador_mano_canta_truco = jugador_mano.cantar_truco()
        otro_canta_truco = False

        if jugador_mano_canta_truco or otro.cantar_truco():
            truco_aceptado, puntos_truco = self.proceso_truco(
                jugador_mano_canta_truco, otro_canta_truco
            )
        else:
            print("Nadie cantó truco. Se juega la ronda por 1 punto.")
            truco_aceptado, puntos_truco = True, 1

        if not truco_aceptado:
            print(f"\nPuntaje final de la mano: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")
            return

        ronda = Ronda(self.jugador_mano_actual, self.j1, self.j2)
        ganador = ronda.jugar_ronda()
        if ganador:
            ganador.puntos += puntos_truco
            print(f"{ganador.nombre} obtiene {puntos_truco} puntos.")

        print(f"\nPuntaje final de la mano: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")

    def proceso_envido(self):
        # Confiar en los valores por defecto definidos en envido.py
        envido = Envido(self.j1, self.j2, self.jugador_mano_actual)
        puntos = envido.jugar_envido()
        return puntos

    # Para uso en tests: delegar en Envido._resolver_envido
    def _resolver_envido(self, j1: Jugador, j2: Jugador):
        envido = Envido(self.j1, self.j2, self.jugador_mano_actual)
        # Envido._resolver_envido espera (j1, j2, puntos) when called from processing
        # Pero los tests llaman directamente a _resolver_envido(j1,j2) esperando que se resuelva
        # con el valor por defecto de ENVIDO_VAL (2). Usamos ese valor aquí.
        return envido._resolver_envido(j1, j2, puntos=envido.ENVIDO_VAL)

    def proceso_truco(self, jugador_mano_canta_truco = False, otro_canta_truco = False):
        # Confiar en los valores por defecto definidos en truco.py
        truco = Truco(self.j1, self.j2, self.jugador_mano_actual)
        return truco.jugar_truco(jugador_mano_canta_truco, otro_canta_truco)

    def jugar_partida(self):
        self._elegir_puntaje_objetivo()
        print(f"Comienza la partida a {self.puntos_a} puntos.")
        self.j1.puntos = 0
        self.j2.puntos = 0

        while all(j.puntos < self.puntos_a for j in (self.j1, self.j2)):
            self.empezar_una_mano()

        ganador = self.j1 if self.j1.puntos >= self.puntos_a else self.j2
        print(f"\n--- Fin de la partida. Ganador: {ganador.nombre} con {ganador.puntos} puntos ---")

    def _elegir_puntaje_objetivo(self):
        while True:
            opt = input("Elegir puntaje objetivo (15/30): ").strip()
            if opt in ("15", "30"):
                self.puntos_a = int(opt)
                return
            print("Opción inválida. Ingresá 15 o 30.")
