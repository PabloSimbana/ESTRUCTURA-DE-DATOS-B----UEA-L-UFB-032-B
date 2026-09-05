class TorneoFutbolApp:
    def __init__(self):
        # Conjunto para almacenar nombres de equipos únicos y evitar duplicados
        self.equipos = set()
        # Diccionario principal: clave = nombre del equipo, valor = conjunto de jugadores (sets para evitar jugadores duplicados)
        self.torneo = {}
        # Diccionario secundario para búsqueda rápida de información de jugadores (clave: ID o nombre del jugador, valor: detalles)
        self.registro_jugadores = {}

    def registrar_equipo(self, nombre_equipo):
        nombre = nombre_equipo.strip().title()
        if nombre in self.equipos:
            return f"El equipo '{nombre}' ya se encuentra registrado."
        self.equipos.add(nombre)
        self.torneo[nombre] = set()
        return f"Equipo '{nombre}' registrado exitosamente."

    def registrar_jugador(self, nombre_equipo, id_jugador, nombre_jugador, posicion):
        equipo = nombre_equipo.strip().title()
        if equipo not in self.equipos:
            return f"Error: El equipo '{equipo}' no existe. Regístrelo primero."
        if id_jugador in self.registro_jugadores:
            return f"Error: El jugador con ID {id_jugador} ya está registrado en el torneo."

        # Añadir al conjunto de jugadores del equipo
        self.torneo[equipo].add(id_jugador)
        # Registrar metadatos del jugador
        self.registro_jugadores[id_jugador] = {
            "nombre": nombre_jugador,
            "equipo": equipo,
            "posicion": posicion
        }
        return f"Jugador '{nombre_jugador}' agregado a '{equipo}' con éxito."

    def consultar_equipo(self, nombre_equipo):
        equipo = nombre_equipo.strip().title()
        if equipo not in self.equipos:
            return f"El equipo '{equipo}' no está registrado."

        ids_jugadores = self.torneo[equipo]
        detalles = [self.registro_jugadores[jid] for jid in ids_jugadores]
        return {
            "equipo": equipo,
            "total_jugadores": len(ids_jugadores),
            "jugadores": detalles
        }

    def generar_reporteria_general(self):
        reporte = {}
        for equipo, ids_jugadores in self.torneo.items():
            reporte[equipo] = [self.registro_jugadores[jid]["nombre"] for jid in ids_jugadores]
        return reporte


# --- Ejemplo de Uso del Sistema ---
if __name__ == "__main__":
    app = TorneoFutbolApp()

    # Registro de equipos
    print(app.registrar_equipo("Deportivo Quito"))
    print(app.registrar_equipo("Independiente del Valle"))

    # Registro de jugadores
    print(app.registrar_equipo("Deportivo Quito"))  # Prueba duplicado
    print(app.registrar_jugador("Deportivo Quito", "J001", "Carlos Pérez", "Delantero"))
    print(app.registrar_jugador("Deportivo Quito", "J002", "Luis Gómez", "Mediocampista"))
    print(app.registrar_jugador("Independiente del Valle", "J003", "Andrés Minda", "Portero"))

    # Consulta por equipo
    import json

    print("\nConsulta Equipo Deportivo Quito:")
    print(json.dumps(app.consultar_equipo("Deportivo Quito"), indent=4, ensure_ascii=False))

    # Reportería general
    print("\nReportería General del Torneo:")
    print(json.dumps(app.generar_reporteria_general(), indent=4, ensure_ascii=False))
