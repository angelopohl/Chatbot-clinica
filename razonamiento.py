from percepcion import Percepcion
from memoria import MemoriaCortoPlazo, MemoriaLargoPlazo
from herramientas import CajaDeHerramientas
from dataclasses import dataclass

@dataclass
class Decision:
    tipo: str
    herramienta: str = None
    argumentos: dict = None
    contenido: str = None

class MotorRazonamiento:
    def __init__(self, herramientas: CajaDeHerramientas):
        self.herramientas = herramientas
    
    def razonar(self, percepcion: Percepcion, mcp: MemoriaCortoPlazo, mlp: MemoriaLargoPlazo) -> Decision:
        intencion = percepcion.intencion
        
        if intencion == "consultar_horarios":
            return Decision(tipo="usar_herramienta", herramienta="consultar_horarios", argumentos={})
        
        elif intencion == "agendar_cita":
            # Ya no extraemos fecha aquí, dejamos que el agente principal maneje el estado
            return Decision(tipo="responder", contenido="📆 Para agendar una cita, escríbeme la fecha y hora así: `2026-08-20 12:00`")
        
        elif intencion == "mis_citas":
            return Decision(tipo="usar_herramienta", herramienta="obtener_citas", argumentos={"telefono": "wasapear_user"})
        
        elif intencion == "cancelar_cita":
            import re
            id_match = re.search(r'\b(\d+)\b', percepcion.texto_crudo)
            if id_match:
                return Decision(tipo="usar_herramienta", herramienta="cancelar_cita", argumentos={"cita_id": int(id_match.group(1)), "telefono": "wasapear_user"})
            else:
                return Decision(tipo="responder", contenido="Para cancelar, necesito el ID de la cita. Escríbelo así: `cancelar cita 123`")
        
        else:
            return Decision(tipo="responder", contenido="😊 Hola, soy el asistente de citas. Puedo ayudarte a:\n• Consultar horarios disponibles\n• Agendar una cita\n• Ver tus citas\n• Cancelar cita\n\n¿Qué necesitas?")