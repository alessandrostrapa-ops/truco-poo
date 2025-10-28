from partida import Partida
from jugador import Bot, Humano

def jugar_truco():
    print("¡Bienvenido al juego de Truco!")
    nombre = input("Ingresa tu nombre: ").strip()
    humano = Humano(nombre)
    bot = Bot("Bot")
    partida = Partida(humano, bot)
    partida.jugar_partida()

if __name__ == "__main__":
    jugar_truco()
