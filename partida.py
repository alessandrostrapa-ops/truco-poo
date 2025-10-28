# partida.py
# Define la clase Partida
from typing import Optional
from jugador import Jugador, Bot, Humano
from mano import Mano
from ranking_truco import comparar_cartas
import random

class Partida:
    def proceso_envido(self):
        jugador_mano = self.jugador_mano_actual
        otro = self._otro(jugador_mano)

        if jugador_mano.cantar_envido():
            return self._procesar_envido_entre(jugador_mano, otro)
        elif otro.cantar_envido():
            return self._procesar_envido_entre(otro, jugador_mano)
        else:
            print("Nadie canta envido.")
            return None

    def _procesar_envido_entre(self, quien_canta, quien_responde):
        print(f"{quien_canta.nombre} canta ENVIDO.")
        real = False

        # ¿el otro jugador sube a Real Envido?
        if isinstance(quien_responde, Bot):
            if quien_responde.puntos >= 29 and quien_responde.cantar_envido():
                real = True
        else:
            while True:
                try:
                    respuesta = input(f"{quien_responde.nombre}, ¿querés cantar REAL ENVIDO antes de responder? (s/n): ").strip().lower()
                except Exception:
                    print("Entrada inválida. Intentá de nuevo.")
                    continue
                if respuesta in ('s', 'n'):
                    real = respuesta == 's'
                    break
                print("Opción inválida. Ingresá 's' o 'n'.")

        if real:
            print(f"{quien_responde.nombre} canta REAL ENVIDO sobre ENVIDO.")
            # ahora quien debe aceptar/rechazar es quien_canta
            acepta = quien_canta.responder_envido(self.ENVIDO_VAL + self.REAL_ENVIDO_VAL)
            if acepta:
                print(f"{quien_canta.nombre} acepta REAL ENVIDO.")
                self._resolver_envido(quien_canta, quien_responde, puntos=self.ENVIDO_VAL + self.REAL_ENVIDO_VAL)
                return 0
            else:
                puntos_rechazo = 2
                print(f"{quien_canta.nombre} rechaza REAL ENVIDO. {quien_responde.nombre} gana {puntos_rechazo} puntos")
                quien_responde.puntos += puntos_rechazo
                return puntos_rechazo
        else:
            acepta = quien_responde.responder_envido(self.ENVIDO_VAL)
            if acepta:
                print(f"{quien_responde.nombre} acepta el envido.")
                self._resolver_envido(quien_canta, quien_responde, puntos=self.ENVIDO_VAL)
                return 0
            else:
                puntos_rechazo = 1
                print(f"{quien_responde.nombre} rechaza el envido. {quien_canta.nombre} obtiene {puntos_rechazo} punto")
                quien_canta.puntos += puntos_rechazo
                return puntos_rechazo

    """Controla las manos y el flujo de envido/truco."""
    def __init__(self, jugador1: Jugador, jugador2: Jugador, puntos_a: int = 30):
        if not isinstance(jugador1, Humano) or not isinstance(jugador2, Bot):
            raise ValueError("La partida debe ser entre un jugador humano y un bot")#esto es necesario?
        self.j1 = jugador1  # Humano
        self.j2 = jugador2  # Bot
        self.puntos_a = puntos_a
        self.jugador_mano_actual: Optional[Jugador] = None
        # valores por defecto
        self.TRUCO_VAL = 2
        self.RETRUCO_VAL = 3
        self.VALE4_VAL = 4
        self.ENVIDO_VAL = 2
        self.REAL_ENVIDO_VAL = 3

    def elegir_mano_inicial(self):
        self.jugador_mano_actual = random.choice([self.j1, self.j2])

    def alternar_mano(self):
        self.jugador_mano_actual = self.j1 if self.jugador_mano_actual is self.j2 else self.j2

    def _otro(self, jugador: Jugador) -> Jugador:
        return self.j1 if jugador is self.j2 else self.j2

    def empezar_una_mano(self):
        if self.jugador_mano_actual is None:
            self.elegir_mano_inicial()
        else:
            self.alternar_mano()
        mano = Mano(self.j1, self.j2)
        mano.repartir()
        print("\n=== Nueva mano ===")
        print(f"\n{self.jugador_mano_actual.nombre} es mano.")
        print(f"\n{self.j1.nombre} cartas: {self.j1.mostrar_mano()}")
        print(f"{self.j2.nombre} cartas: {self.j2.mostrar_mano()}")

        # 1. Resolver envido (si alguien lo canta)
        self.proceso_envido()

        # 2. SIEMPRE ofrecer truco al jugador mano antes de jugar cartas
        while True:
            jugador_mano_canta_truco = self.jugador_mano_actual.cantar_truco()
            if jugador_mano_canta_truco:
                otro_canta_truco = False
                truco_aceptado, puntos_truco = self.proceso_truco(jugador_mano_canta_truco, otro_canta_truco)
                if truco_aceptado:
                    if puntos_truco == self.TRUCO_VAL:
                        # Truco aceptado, jugar ronda por puntos de truco
                        ganador = self.jugar_ronda()
                        if ganador:
                            ganador.puntos += puntos_truco
                            print(f"{ganador.nombre} obtiene {puntos_truco} puntos.")
                        print(f"\nPuntaje final de la mano: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")
                        break
                    else:
                        # Si hubo retruco/vale4, jugar ronda por esos puntos
                        ganador = self.jugar_ronda()
                        if ganador:
                            ganador.puntos += puntos_truco
                            print(f"{ganador.nombre} obtiene {puntos_truco} puntos.")
                        print(f"\nPuntaje final de la mano: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")
                        break
                else:
                    # Truco rechazado, fin de mano
                    print(f"\nPuntaje final de la mano: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")
                    return
            else:
                # Si no se canta truco, preguntar si el otro quiere cantar truco
                otro = self._otro(self.jugador_mano_actual)
                otro_canta_truco = otro.cantar_truco() if hasattr(otro, 'cantar_truco') else False
                if otro_canta_truco:
                    truco_aceptado, puntos_truco = self.proceso_truco(False, True)
                    if truco_aceptado:
                        ganador = self.jugar_ronda()
                        if ganador:
                            ganador.puntos += puntos_truco
                            print(f"{ganador.nombre} obtiene {puntos_truco} puntos.")
                        print(f"\nPuntaje final de la mano: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")
                        break
                    else:
                        print(f"\nPuntaje final de la mano: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")
                        return
                else:
                    # Si nadie canta truco, jugar ronda por 1 punto
                    print("Nadie cantó truco. Se juega la ronda por 1 punto.")
                    ganador = self.jugar_ronda()
                    if ganador:
                        ganador.puntos += 1
                    print(f"\nPuntaje final de la mano: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")
                    break

    def _resolver_envido(self, j1: Jugador, j2: Jugador, puntos: int = None):
        # Resuelve el envido entre j1 y j2. Si 'puntos' es pasado, se usa ese valor;
        # si no, se usa ENVIDO_VAL por defecto.
        v1 = j1.calcular_valor_envido()
        v2 = j2.calcular_valor_envido()
        print(f" {j1.nombre} tiene {v1} de envido.")
        print(f" {j2.nombre} tiene {v2} de envido.")
        if v1 > v2:
            ganador = j1
        elif v2 > v1:
            ganador = j2
        else:
            ganador = self.jugador_mano_actual
        puntos_asignar = puntos if puntos is not None else self.ENVIDO_VAL
        print(f"-- {ganador.nombre} gana el envido. Obtiene {puntos_asignar} puntos.")
        ganador.puntos += puntos_asignar

    def proceso_truco(self, jugador_mano_canta_truco=False, otro_canta_truco=False):
        jugador_mano = self.jugador_mano_actual
        otro = self._otro(jugador_mano)
        # prioridad: jugador_mano primero, luego el otro
        if jugador_mano_canta_truco:
            return self._procesar_truco_oferta(jugador_mano, otro)
        elif otro_canta_truco:
            return self._procesar_truco_oferta(otro, jugador_mano)
        else:
            return True, 1  # Nadie canta truco, ronda por 1 punto

    def _procesar_truco_oferta(self, quien_canta, quien_responde):
        """
        Wrapper que decide si el que canta es la 'mano' inicial y delega
        en la implementación general _procesar_truco_entre.
        Devuelve (aceptado: bool, puntos: int).
        """
        es_mano_inicial = (quien_canta is self.jugador_mano_actual)
        return self._procesar_truco_entre(quien_canta, quien_responde, es_mano_inicial)


    def _procesar_truco_entre(self, iniciador, respondedor, iniciador_es_mano: bool):
        """
        Lógica generalizada para procesar una oferta de Truco:
        - iniciador: quien inicia la oferta
        - respondedor: quien debe responder (y puede subir)
        - iniciador_es_mano: si True, usamos la regla de la rama 'A' (la original)
        Retorna (aceptado: bool, puntos: int).
        """
        print(f"{iniciador.nombre} canta TRUCO.")
        actual = self.TRUCO_VAL

        # Preguntamos si el respondedor intenta una subida (retruco/vale4)
        subida = 0
        if hasattr(respondedor, 'cantar_retruco_o_vale4'):
            consulta_val = actual if iniciador_es_mano else self.TRUCO_VAL
            subida = respondedor.cantar_retruco_o_vale4(consulta_val)

        if subida:
            nombre_subida = "RETRUCO" if subida == self.RETRUCO_VAL else "VALE CUATRO"
            if iniciador_es_mano:
                print(f"{respondedor.nombre} pide subida a {nombre_subida}.")
            else:
                print(f"{respondedor.nombre} canta {nombre_subida}.")

            # Si la subida es retruco, antes de aceptar, el iniciador puede subir a vale cuatro
            if subida == self.RETRUCO_VAL and hasattr(iniciador, 'cantar_retruco_o_vale4'):
                subir_mas = iniciador.cantar_retruco_o_vale4(self.RETRUCO_VAL)
                if subir_mas == self.VALE4_VAL:
                    print(f"{iniciador.nombre} pide subida a VALE CUATRO.")
                    acepta_vale4 = respondedor.responder_truco("vale cuatro")
                    if not acepta_vale4:
                        print(f"{respondedor.nombre} rechaza la subida. {iniciador.nombre} obtiene 1 punto. Fin de la mano.")
                        iniciador.puntos += 1
                        return False, 1
                    actual = self.VALE4_VAL
                else:
                    acepta = iniciador.responder_truco("retruco")
                    if not acepta:
                        if iniciador_es_mano:
                            print(f"{iniciador.nombre} rechaza la subida. {respondedor.nombre} obtiene 1 punto. Fin de la mano.")
                            respondedor.puntos += 1
                            return False, 1
                        else:
                            puntos_rechazo = 2
                            print(f"{iniciador.nombre} rechaza el retruco. {respondedor.nombre} gana {puntos_rechazo} punto(s). Fin de la mano.")
                            respondedor.puntos += puntos_rechazo
                            return False, puntos_rechazo
                    actual = self.RETRUCO_VAL
            elif subida == self.VALE4_VAL:
                acepta = iniciador.responder_truco("vale cuatro")
                if not acepta:
                    puntos_rechazo = 3
                    print(f"{iniciador.nombre} rechaza el vale cuatro. {respondedor.nombre} gana {puntos_rechazo} punto(s). Fin de la mano.")
                    respondedor.puntos += puntos_rechazo
                    return False, puntos_rechazo
                actual = self.VALE4_VAL

        else:
            # No hubo subida: la respuesta normal al truco base
            acepta = respondedor.responder_truco("truco")
            if not acepta:
                puntos_rechazo = 1
                print(f"{respondedor.nombre} rechaza el truco. {iniciador.nombre} obtiene {puntos_rechazo} punto(s). Fin de la mano.")
                iniciador.puntos += puntos_rechazo
                return False, puntos_rechazo

        # Si llegamos hasta acá, la oferta se aceptó (posible con subidas) y actual contiene el valor vigente
        return True, actual

    def jugar_ronda(self):
        print("\n=== JUGAR RONDAS ===")
        mano_j1 = self.j1.mano.copy()
        mano_j2 = self.j2.mano.copy()
        victorias = {self.j1: 0, self.j2: 0}
        ganador_primera = None
        primera_empatada = False
        nombres_rondas = ["Primera", "Segunda", "Tercera"]
        empieza = self.jugador_mano_actual
        for nro_ronda in range(3):
            print(f"\n--- {nombres_rondas[nro_ronda]} ---")
            print(f"\nEmpieza {empieza.nombre}.")
            otro = self._otro(empieza)
            mostrado_c1 = False
            mano_empieza = mano_j1 if empieza is self.j1 else mano_j2
            mano_otro = mano_j1 if otro is self.j1 else mano_j2

            if isinstance(empieza, Humano):
                while True:
                    print(f"Tus cartas: ")
                    for idx, carta in enumerate(mano_empieza):
                        print(f"  [{idx}] {carta}")
                    try:
                        idx = int(input(f"Elegí la carta a jugar: "))
                        if 0 <= idx < len(mano_empieza):
                            c1 = mano_empieza.pop(idx)
                            break
                        else:
                            print("Índice fuera de rango.")
                    except ValueError:
                        print("Debes ingresar un número válido.")
            else:
                c1 = mano_empieza.pop(0)
                # si el que empieza es Bot y el otro es humano, se muestra la carta jugada por el Bot para que el humano pueda elegir su respuesta.
                if isinstance(otro, Humano):
                    print(f"{empieza.nombre} juega «{c1}»")
                    mostrado_c1 = True

            if isinstance(otro, Humano):
                while True:
                    print(f"Tus cartas: ")
                    for idx, carta in enumerate(mano_otro):
                        print(f"  [{idx}] {carta}")
                    try:
                        idx = int(input(f"Elegí la carta a jugar: "))
                        if 0 <= idx < len(mano_otro):
                            c2 = mano_otro.pop(idx)
                            break
                        else:
                            print("Índice fuera de rango.")
                    except ValueError:
                        print("Debes ingresar un número válido.")
            else:
                c2 = mano_otro.pop(0)

            # mostrar jugadas evitando duplicar la carta del que empezó si ya fue mostrada.
            if mostrado_c1:
                print(f"{otro.nombre} juega «{c2}»")
            else:
                print(f"{self.j1.nombre} juega «{c1 if self.j1 is empieza else c2}»")
                print(f"{self.j2.nombre} juega «{c2 if self.j2 is otro else c1}»")

            # Comparar las cartas usando el ranking habitual
            cmp = comparar_cartas(c1, c2)
            # Además, aplicar la regla de "parda por mismo valor":
            # si ambas cartas tienen el mismo valor numérico y ninguna de las
            # dos es una carta especial para el truco, se considera parda
            # (empate indiferente al palo). Esto cubre casos como 12 vs 12.
            misma_cifra = c1.valor == c2.valor
            son_especiales = c1.es_buena_truco() or c2.es_buena_truco()
            if misma_cifra and not son_especiales:
                res = 0
            else:
                # usar el resultado del comparador habitual
                res = cmp
            if res == 1:
                ganador = empieza
            elif res == -1:
                ganador = otro
            else:
                # Empate: aplicar reglas especiales (parda / desempates)
                if nro_ronda == 0:
                    # Primera ronda empatada -> marcar para aplicar 'parda la mejor' en la segunda
                    primera_empatada = True
                    ganador = None
                    print("** Empate en la primera ronda (se jugará 'parda la mejor' en la siguiente)")
                elif victorias[self.j1] != victorias[self.j2]:
                    # Si alguien ya tiene más victorias (por ejemplo ganó la primera)
                    # la baza empatada se adjudica a quien tenga más victorias.
                    ganador = self.j1 if victorias[self.j1] > victorias[self.j2] else self.j2
                    print(f"** Empate: la ronda se adjudica a {ganador.nombre} por tener más bazas ganadas.")
                elif nro_ronda == 1 and primera_empatada:
                    # Primera fue parda; en la segunda se juega 'parda la mejor' ->
                    # gana quien tuvo la carta más fuerte en esta segunda ronda.
                    cmp = comparar_cartas(c1, c2)
                    if cmp == 1:
                        ganador = empieza
                    elif cmp == -1:
                        ganador = otro
                    else:
                        # Caso extremo (empate absoluto, improbable): dar ventaja a la mano
                        ganador = self.jugador_mano_actual
                    print(f"** Empate en segunda tras parda: la ronda se adjudica a {ganador.nombre} por 'parda la mejor'.")
                elif nro_ronda == 2 and victorias[self.j1] == victorias[self.j2] == 1:
                    # Si cada uno ganó una y la tercera queda empatada, gana quien ganó la primera.
                    ganador = ganador_primera if ganador_primera is not None else self.jugador_mano_actual
                    print(f"** Empate en la tercera: gana {ganador.nombre} por haber ganado la primera ronda.")
                else:
                    ganador = None

            if ganador:
                print(f"{ganador.nombre} gana la {nombres_rondas[nro_ronda]} ronda.")
                victorias[ganador] += 1
                empieza = ganador
                if nro_ronda == 0:
                    ganador_primera = ganador
                # Si la primera fue parda y estamos en la segunda, quien gane la
                # segunda se lleva la mano (regla: 'parda la mejor'). No hace falta
                # jugar la tercera.
                if primera_empatada and nro_ronda == 1:
                    print(f"\n-- {ganador.nombre} gana la mano por 'parda la mejor'.")
                    return ganador
            else:
                print("** Empate ")

            for j in (self.j1, self.j2):
                if victorias[j] == 2:
                        print(f"\n-- {j.nombre} gana (2 de 3 rondas ganadas).")
                        return j
        # Resultado final si se llegaron a 3 bazas
        if victorias[self.j1] > victorias[self.j2]:
            ganador = self.j1
        elif victorias[self.j2] > victorias[self.j1]:
            ganador = self.j2
        else:
            # Desempatar: primero intenta con quien ganó la primera baza; si no hubo,
            # se reserva la ventaja a la mano inicial.
            ganador = ganador_primera if ganador_primera is not None else self.jugador_mano_actual
        print(f"\n-- {ganador.nombre} gana la ronda por desempate")
        return ganador

    def jugar_partida(self):
        # Pregunta por puntaje objetivo (solo acepta 15 o 30)
        while True:
            try:
                opt = input("Elegir puntaje objetivo (15/30): ").strip()
            except Exception:
                print("Entrada inválida. Intentá de nuevo.")
                continue
            if opt == "30":
                self.puntos_a = 30
                break
            elif opt == "15":
                self.puntos_a = 15
                break
            else:
                print("Opción inválida. Ingresá 15 o 30.")

        print(f"Comienza la partida a {self.puntos_a} puntos.")
        # Reiniciar puntajes
        self.j1.puntos = 0
        self.j2.puntos = 0
        # Jugar manos hasta que alguien alcance puntos_a
        while self.j1.puntos < self.puntos_a and self.j2.puntos < self.puntos_a:
            self.empezar_una_mano()
            #print(f" # Puntaje actual: {self.j1.nombre} = {self.j1.puntos}, {self.j2.nombre} = {self.j2.puntos}")

        if self.j1.puntos >= self.puntos_a:
            ganador = self.j1
        else:
            ganador = self.j2
        print(f"\n--- Fin de la partida. Ganador: {ganador.nombre} con {ganador.puntos} puntos ---")
