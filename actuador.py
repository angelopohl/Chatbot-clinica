from razonamiento import Decision
from herramientas import CajaDeHerramientas
from memoria import MemoriaCortoPlazo, MemoriaLargoPlazo
from typing import Any

class Actuador:
    def __init__(self, herramientas: CajaDeHerramientas, mcp: MemoriaCortoPlazo, mlp: MemoriaLargoPlazo):
        self.herramientas = herramientas
        self.mcp = mcp
        self.mlp = mlp
        self.respuesta_para_usuario = None  # almacena la respuesta a enviar
    
    def ejecutar(self, decision: Decision) -> Any:
        if decision.tipo == "usar_herramienta":
            resultado = self.herramientas.invocar(decision.herramienta, **(decision.argumentos or {}))
            # Convertir resultado a texto para el usuario
            if decision.herramienta == "consultar_horarios":
                self.respuesta_para_usuario = f"Horarios disponibles: {', '.join(resultado)}. ¿Cuál prefieres?"
            elif decision.herramienta == "guardar_cita":
                self.respuesta_para_usuario = f"Cita guardada. {resultado.get('mensaje', '')}"
            else:
                self.respuesta_para_usuario = str(resultado)
            return resultado
        elif decision.tipo == "responder":
            self.respuesta_para_usuario = decision.contenido
            return decision.contenido
        elif decision.tipo == "memorizar":
            self.mlp.almacenar(decision.contenido)
            self.respuesta_para_usuario = "Recordado."
            return None
        else:
            return None
    
    def obtener_respuesta(self) -> str:
        return self.respuesta_para_usuario