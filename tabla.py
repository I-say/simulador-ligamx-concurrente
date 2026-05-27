class TablaPosiciones:
    def __init__(self, equipos):
        self.datos = {}

        for equipo in equipos:
            self.datos[equipo] = {
                "PJ": 0,
                "GF": 0,
                "GC": 0,
                "PTS": 0,
            }

    def registrar_resultado(self, local, visitante, goles_local, goles_visitante):
        self.datos[local]["PJ"] += 1
        self.datos[visitante]["PJ"] += 1

        self.datos[local]["GF"] += goles_local
        self.datos[local]["GC"] += goles_visitante
        self.datos[visitante]["GF"] += goles_visitante
        self.datos[visitante]["GC"] += goles_local

        if goles_local > goles_visitante:
            self.datos[local]["PTS"] += 3
        elif goles_visitante > goles_local:
            self.datos[visitante]["PTS"] += 3
        else:
            self.datos[local]["PTS"] += 1
            self.datos[visitante]["PTS"] += 1

    def registrar_jornadas(self, historial):
        for jornada in historial:
            for resultado in jornada["resultados"]:
                self.registrar_resultado(
                    resultado["local"],
                    resultado["visitante"],
                    resultado["goles_local"],
                    resultado["goles_visitante"],
                )

    def mostrar(self):
        ordenados = sorted(
            self.datos.items(),
            key=lambda item: (item[1]["PTS"], item[1]["GF"] - item[1]["GC"]),
            reverse=True,
        )

        print("\nTABLA DE POSICIONES")
        print("-" * 48)
        print(f"{'Equipo':18} {'PJ':>3} {'GF':>3} {'GC':>3} {'PTS':>4}")
        print("-" * 48)

        for equipo, datos in ordenados:
            print(
                f"{equipo:18} {datos['PJ']:>3} {datos['GF']:>3} "
                f"{datos['GC']:>3} {datos['PTS']:>4}"
            )
