equipos = [
    "America",
    "Atlas",
    "Atletico San Luis",
    "Cruz Azul",
    "Guadalajara",
    "Juarez",
    "Leon",
    "Mazatlan",
    "Monterrey",
    "Necaxa",
    "Pachuca",
    "Puebla",
    "Pumas UNAM",
    "Queretaro",
    "Santos Laguna",
    "Tigres UANL",
    "Tijuana",
    "Toluca",
]


def crear_partidos(lista_equipos):
    """Crea partidos usando los equipos de dos en dos."""
    partidos = []

    for i in range(0, len(lista_equipos), 2):
        local = lista_equipos[i]
        visitante = lista_equipos[i + 1]
        partidos.append((local, visitante))

    return partidos
