import random

from equipos import crear_partidos


def crear_nueva_jornada(equipos):
    equipos_mezclados = equipos[:]
    random.shuffle(equipos_mezclados)
    return crear_partidos(equipos_mezclados)


def mostrar_jornada(jornada):
    print(f"\nJornada {jornada['numero']}")
    print("-" * 55)

    for resultado in jornada["resultados"]:
        print(
            f"{resultado['local']} {resultado['goles_local']} - "
            f"{resultado['goles_visitante']} {resultado['visitante']}"
        )


def mostrar_historial(historial):
    if not historial:
        print("\nTodavia no hay jornadas guardadas.")
        return

    for jornada in historial:
        mostrar_jornada(jornada)


def elegir_jornada(historial):
    if not historial:
        print("\nNo hay jornadas para elegir.")
        return None

    try:
        numero = int(input("Numero de jornada: "))
    except ValueError:
        print("Debes escribir un numero.")
        return None

    for jornada in historial:
        if jornada["numero"] == numero:
            return jornada

    print("No existe esa jornada.")
    return None
