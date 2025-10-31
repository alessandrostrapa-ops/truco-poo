from jugador import Jugador

class Truco:
    def __init__(self, jugador1: Jugador, jugador2: Jugador, mano_actual: Jugador,
                truco_val: int = 2, retruco_val: int = 3, vale4_val: int = 4):
        self.j1 = jugador1
        self.j2 = jugador2
        self.mano = mano_actual
        self.TRUCO_VAL = truco_val
        self.RETRUCO_VAL = retruco_val
        self.VALE4_VAL = vale4_val

    def jugar_truco(self, jugador_mano_canta=False, otro_canta=False) -> tuple[bool, int]:
        """
        Ejecuta el proceso de truco completo entre los jugadores.
        Devuelve (aceptado: bool, puntos: int)
        """
        jugador_mano = self.mano
        otro = self.otro(jugador_mano)

        if jugador_mano_canta:
            return self._procesar_truco(jugador_mano, otro, es_mano=True)
        elif otro_canta:
            return self._procesar_truco(otro, jugador_mano, es_mano=False)
        else:
            # nadie canta truco → se juega por 1 punto
            return True, 1

    def otro(self, jugador: Jugador) -> Jugador:
        return self.j2 if jugador is self.j1 else self.j1

    def _procesar_truco(self, quien_canta: Jugador, quien_responde: Jugador, es_mano: bool) -> tuple[bool, int]:
        print(f"{quien_canta.nombre} canta TRUCO.")
        actual = self.TRUCO_VAL

        # verificar si hay subida (retruco o vale cuatro)
        subida = 0
        if hasattr(quien_responde, 'cantar_retruco_o_vale4'):
            subida = quien_responde.cantar_retruco_o_vale4(actual)

        if subida:
            nombre_subida = "RETRUCO" if subida == self.RETRUCO_VAL else "VALE CUATRO"
            print(f"{quien_responde.nombre} canta {nombre_subida}.")

            # si hay retruco, el iniciador puede subir a vale cuatro
            if subida == self.RETRUCO_VAL and hasattr(quien_canta, 'cantar_retruco_o_vale4'):
                subir_mas = quien_canta.cantar_retruco_o_vale4(self.RETRUCO_VAL)
                if subir_mas == self.VALE4_VAL:
                    print(f"{quien_canta.nombre} pide VALE CUATRO.")
                    if not quien_responde.responder_truco("vale cuatro"):
                        print(f"{quien_responde.nombre} rechaza. {quien_canta.nombre} gana 3 puntos.")
                        quien_canta.puntos += 3
                        return False, 3
                    actual = self.VALE4_VAL
                else:
                    if not quien_canta.responder_truco("retruco"):
                        print(f"{quien_canta.nombre} rechaza. {quien_responde.nombre} gana 2 puntos.")
                        quien_responde.puntos += 2
                        return False, 2
                    actual = self.RETRUCO_VAL

            elif subida == self.VALE4_VAL:
                if not quien_canta.responder_truco("vale cuatro"):
                    print(f"{quien_canta.nombre} rechaza. {quien_responde.nombre} gana 3 puntos.")
                    quien_responde.puntos += 3
                    return False, 3
                actual = self.VALE4_VAL

        else:
            # respuesta normal al truco base
            if not quien_responde.responder_truco("truco"):
                print(f"{quien_responde.nombre} rechaza el truco. {quien_canta.nombre} gana 1 punto.")
                quien_canta.puntos += 1
                return False, 1

        # si se llega acá, el canto fue aceptado (con o sin subidas)
        return True, actual
