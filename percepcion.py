import re
from dataclasses import dataclass
from typing import List

@dataclass
class Percepcion:
    texto_crudo: str
    tokens: List[str]
    intencion: str
    entidades: dict

class ModuloPercepcion:
    def percibir(self, entrada: str) -> Percepcion:
        entrada_lower = entrada.lower()
        tokens = entrada_lower.split()
        intencion = "consulta_general"
        entidades = {}
        
        # Detectar intención (con prioridad a "ver citas")
        if any(p in tokens for p in ["mis", "próxima", "ver", "mostrar", "turnos"]):
            intencion = "mis_citas"
        elif any(p in tokens for p in ["cita", "agendar", "reservar", "turno"]):
            intencion = "agendar_cita"
            # Extraer fecha y hora simples (como estaba)
            for i, t in enumerate(tokens):
                if t in ["hoy", "mañana"]:
                    entidades["fecha"] = t
                elif ":" in t and t[0].isdigit():
                    entidades["hora"] = t
                elif t.isdigit() and i+1 < len(tokens) and tokens[i+1] in ["am", "pm"]:
                    entidades["hora"] = f"{t}{tokens[i+1]}"
        elif any(p in tokens for p in ["horario", "disponible", "cuándo"]):
            intencion = "consultar_horarios"
        elif any(p in tokens for p in ["cancelar", "borrar"]):
            intencion = "cancelar_cita"
        
        # Detectar patrones de fecha/hora para agendar (opcional)
        patron_fecha = re.compile(r'(\d{4})[/-](\d{1,2})[/-](\d{1,2})\s+(\d{1,2}):(\d{2})')
        match = patron_fecha.search(entrada)
        if match:
            año, mes, dia, hora, minuto = match.groups()
            entidades["fecha"] = f"{año}-{int(mes):02d}-{int(dia):02d}"
            entidades["hora"] = f"{int(hora):02d}:{minuto}"
            # Si no se detectó intención antes, forzar agendar_cita
            if intencion == "consulta_general":
                intencion = "agendar_cita"
        
        return Percepcion(entrada, tokens, intencion, entidades)