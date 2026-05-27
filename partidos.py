import random
import time


def jugar_partido(local, visitante, cola_resultados, evento_inicio):
    """Simula un partido y guarda el resultado en una cola."""
    evento_inicio.wait()

    print(f"Inicia: {local} vs {visitante}")
    time.sleep(random.uniform(1, 3))

    goles_local = random.randint(0, 5)
    goles_visitante = random.randint(0, 5)

    resultado = {
        "local": local,
        "visitante": visitante,
        "goles_local": goles_local,
        "goles_visitante": goles_visitante,
    }

    cola_resultados.put(resultado)
    return resultado
