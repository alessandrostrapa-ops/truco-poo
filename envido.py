from jugador import Jugador, Bot

class Envido:
    def __init__(self, jugador1: Jugador, jugador2: Jugador, mano_actual: Jugador,
                envido_val: int = 2, real_envido_val: int = 3):
        self.j1 = jugador1
        self.j2 = jugador2
        self.mano = mano_actual
        self.ENVIDO_VAL = envido_val
        self.REAL_ENVIDO_VAL = real_envido_val

    def jugar_envido(self) -> int:
        if self.mano.cantar_envido():
            return self._procesar_envido_entre(self.mano, self.otro(self.mano))
        
        # si mano no canta, el otro puede hacerlo
        otro = self.otro(self.mano)
        if otro.cantar_envido():
            return self._procesar_envido_entre(otro, self.mano)
        
        print("Nadie canta envido.")
        return 0

    def otro(self, jugador: Jugador) -> Jugador:
        return self.j2 if jugador is self.j1 else self.j1

    def _procesar_envido_entre(self, quien_canta: Jugador, quien_responde: Jugador) -> int:
        print(f"{quien_canta.nombre} canta ENVIDO.")
        real = False

        # decidir si se canta Real Envido 
        if isinstance(quien_responde, Bot) and quien_responde.conviene_real_envido():
            real = True
        elif not isinstance(quien_responde, Bot):
            respuesta = input(
                f"{quien_responde.nombre}, ¿querés cantar REAL ENVIDO antes de responder? (s/n): "
            ).strip().lower()
            real = respuesta == 's'

        if real:
            print(f"{quien_responde.nombre} canta REAL ENVIDO sobre ENVIDO.")
            acepta = quien_canta.responder_envido(self.ENVIDO_VAL + self.REAL_ENVIDO_VAL)
            if acepta:
                print(f"{quien_canta.nombre} acepta REAL ENVIDO.")
                return self._resolver_envido(quien_canta, quien_responde,
                                            puntos=self.ENVIDO_VAL + self.REAL_ENVIDO_VAL)
            else:
                print(f"{quien_canta.nombre} rechaza REAL ENVIDO. {quien_responde.nombre} gana 2 puntos.")
                quien_responde.puntos += 2
                return 2

        else:
            acepta = quien_responde.responder_envido(self.ENVIDO_VAL)
            if acepta:
                print(f"{quien_responde.nombre} acepta el envido.")
                return self._resolver_envido(quien_canta, quien_responde, puntos=self.ENVIDO_VAL)
            else:
                print(f"{quien_responde.nombre} rechaza el envido. {quien_canta.nombre} gana 1 punto.")
                quien_canta.puntos += 1
                return 1

    def _resolver_envido(self, j1: Jugador, j2: Jugador, puntos: int) -> int:
        v1 = j1.calcular_valor_envido()
        v2 = j2.calcular_valor_envido()
        print(f"{j1.nombre} tiene {v1} de envido.")
        print(f"{j2.nombre} tiene {v2} de envido.")

        # desempate
        if v1 > v2:
            ganador = j1
        elif v2 > v1:
            ganador = j2
        else:
            ganador = self.mano

        print(f"-- {ganador.nombre} gana el envido. Obtiene {puntos} puntos.")
        ganador.puntos += puntos
        return puntos

