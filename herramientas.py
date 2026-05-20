from typing import List, Dict
from config import HORARIO_DISPONIBLE
from database import guardar_cita_db, obtener_citas_por_telefono_db, cancelar_cita_db

class CajaDeHerramientas:
    def __init__(self):
        self.herramientas = {}
    
    def registrar(self, nombre: str, funcion, descripcion: str):
        self.herramientas[nombre] = {"funcion": funcion, "descripcion": descripcion}
    
    def invocar(self, herramienta_nombre: str, **kwargs):
        if herramienta_nombre in self.herramientas:
            return self.herramientas[herramienta_nombre]["funcion"](**kwargs)
        else:
            return f"Herramienta {herramienta_nombre} no encontrada"

# ========== HERRAMIENTAS ==========
def consultar_horarios(fecha: str = None) -> List[str]:
    return HORARIO_DISPONIBLE

def guardar_cita(nombre: str, fecha: str, hora: str, telefono: str) -> dict:
    cita_id = guardar_cita_db(telefono, nombre, fecha, hora)
    return {"status": "ok", "cita_id": cita_id, "mensaje": f"Cita agendada para {nombre} el {fecha} a las {hora}"}

def obtener_citas(telefono: str) -> str:
    citas = obtener_citas_por_telefono_db(telefono)
    if not citas:
        return "No tienes citas agendadas."
    resultado = "📋 Tus citas:\n"
    for c in citas:
        resultado += f"- {c['fecha']} {c['hora']} (ID: {c['id']})\n"
    return resultado

def cancelar_cita(cita_id: int, telefono: str) -> str:
    if cancelar_cita_db(cita_id, telefono):
        return f"✅ Cita {cita_id} cancelada correctamente."
    else:
        return f"❌ No se encontró la cita con ID {cita_id} para tu número."