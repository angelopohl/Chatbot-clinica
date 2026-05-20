from collections import deque
from typing import List, Dict, Any

class MemoriaCortoPlazo:
    def __init__(self, capacidad=10):
        self.buffer = deque(maxlen=capacidad)
    
    def agregar(self, rol: str, contenido: str):
        self.buffer.append({"rol": rol, "contenido": contenido})
    
    def obtener_historial(self) -> List[Dict]:
        return list(self.buffer)

class MemoriaLargoPlazo:
    def __init__(self):
        self.hechos = []  # lista de dicts con "hecho" y "timestamp"
    
    def almacenar(self, hecho: str):
        import time
        self.hechos.append({"hecho": hecho, "timestamp": time.time()})
    
    def buscar(self, palabras_clave: List[str]) -> List[str]:
        resultados = []
        for h in self.hechos:
            if any(k in h["hecho"].lower() for k in palabras_clave):
                resultados.append(h["hecho"])
        return resultados