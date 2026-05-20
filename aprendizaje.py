class ModuloAprendizaje:
    def __init__(self):
        self.estadisticas = {
            "interacciones": 0,
            "herramientas_usadas": 0,
            "respuestas_directas": 0
        }
    
    def registrar(self, decision):
        self.estadisticas["interacciones"] += 1
        if decision.tipo == "usar_herramienta":
            self.estadisticas["herramientas_usadas"] += 1
        elif decision.tipo == "responder":
            self.estadisticas["respuestas_directas"] += 1
    
    def reportar(self):
        return self.estadisticas