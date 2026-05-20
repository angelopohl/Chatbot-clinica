from razonamiento import Decision

class Planificador:
    def planificar(self, decision: Decision) -> list:
        # devolvemos la misma decisión como un plan de 1 paso
        return [decision]