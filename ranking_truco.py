from carta import Carta, PALOS

RANGOS_TRUCO = {}

def generar_ranking():
    """
    Asigna un valor numérico a cada carta según el ranking del Truco de la más débil a la más fuerte.
    """
    debil_a_fuerte = [
        (4, "all"),
        (5, "all"),
        (6, "all"),
        (7, ["copa", "basto"]),
        (10, "all"),
        (11, "all"),
        (12, "all"),
        (1, ["copa", "oro"]),
        (2, "all"),
        (3, "all"),
        (7, ["oro"]),
        (7, ["espadas"]),
        (1, ["basto"]),
        (1, ["espadas"]),
    ]

    rango = 1
    for valor, palos in debil_a_fuerte:
        if palos == "all":
            for p in PALOS:
                RANGOS_TRUCO[(valor, p)] = rango
                rango += 1
        else:
            for p in palos:
                RANGOS_TRUCO[(valor, p)] = rango
                rango += 1

# crear el ranking al importar
generar_ranking()

def comparar_cartas(c1: 'Carta', c2: 'Carta') -> int:
    """
    Devuelve: 
    1  si gana c1
    -1  si gana c2
    0  si hay empate
    """
    v1 = RANGOS_TRUCO[(c1.valor, c1.palo)]
    v2 = RANGOS_TRUCO[(c2.valor, c2.palo)]
    if v1 > v2:
        return 1
    if v2 > v1:
        return -1
    return 0
