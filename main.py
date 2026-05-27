import threading
import time
from concurrent.futures import ThreadPoolExecutor
from queue import Queue

from equipos import equipos
from jornadas import crear_nueva_jornada, elegir_jornada, mostrar_historial
from partidos import jugar_partido
from tabla import TablaPosiciones


def recibir_resultados(cola_resultados, resultados, lock_resultados, total_partidos):
    partidos_registrados = 0

    while partidos_registrados < total_partidos:
        resultado = cola_resultados.get()

        # El lock evita que dos hilos cambien la lista al mismo tiempo.
        with lock_resultados:
            resultados.append(resultado)

        print(
            f"Final: {resultado['local']} {resultado['goles_local']} - "
            f"{resultado['goles_visitante']} {resultado['visitante']}"
        )

        partidos_registrados += 1
        cola_resultados.task_done()


def simular_jornada(partidos):
    resultados = []
    cola_resultados = Queue()
    lock_resultados = threading.Lock()
    evento_inicio = threading.Event()

    hilo_resultados = threading.Thread(
        target=recibir_resultados,
        args=(cola_resultados, resultados, lock_resultados, len(partidos)),
    )
    hilo_resultados.start()

    print("\nLos partidos iniciaran en 2 segundos...\n")
    time.sleep(2)
    evento_inicio.set()

    with ThreadPoolExecutor(max_workers=4) as executor:
        for local, visitante in partidos:
            executor.submit(jugar_partido, local, visitante, cola_resultados, evento_inicio)

    hilo_resultados.join()
    return resultados


def mostrar_tabla_general(historial):
    tabla = TablaPosiciones(equipos)
    tabla.registrar_jornadas(historial)
    tabla.mostrar()


def guardar_nueva_jornada(historial):
    partidos = crear_nueva_jornada(equipos)
    numero = len(historial) + 1

    print(f"\nJornada {numero}")
    resultados = simular_jornada(partidos)
    historial.append({"numero": numero, "partidos": partidos, "resultados": resultados})
    mostrar_tabla_general(historial)


def repetir_jornada(historial):
    jornada = elegir_jornada(historial)

    if jornada is None:
        return

    print(f"\nRepitiendo jornada {jornada['numero']}")
    jornada["resultados"] = simular_jornada(jornada["partidos"])
    mostrar_tabla_general(historial)


def borrar_jornada(historial):
    jornada = elegir_jornada(historial)

    if jornada is None:
        return

    historial.remove(jornada)

    for i, jornada_guardada in enumerate(historial, start=1):
        jornada_guardada["numero"] = i

    print("Jornada borrada.")


def borrar_todo(historial):
    historial.clear()
    print("Se borraron todas las jornadas.")


def mostrar_menu():
    print("\nSIMULADOR LIGA MX")
    print("1. Simular nueva jornada")
    print("2. Ver jornadas")
    print("3. Ver tabla general")
    print("4. Repetir una jornada")
    print("5. Borrar una jornada")
    print("6. Borrar todo")
    print("7. Salir")


def main():
    historial = []

    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            guardar_nueva_jornada(historial)
        elif opcion == "2":
            mostrar_historial(historial)
        elif opcion == "3":
            mostrar_tabla_general(historial)
        elif opcion == "4":
            repetir_jornada(historial)
        elif opcion == "5":
            borrar_jornada(historial)
        elif opcion == "6":
            borrar_todo(historial)
        elif opcion == "7":
            print("Programa terminado.")
            break
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()
