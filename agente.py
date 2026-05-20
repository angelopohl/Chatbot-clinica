from percepcion import ModuloPercepcion
from memoria import MemoriaCortoPlazo, MemoriaLargoPlazo
from herramientas import CajaDeHerramientas, consultar_horarios, guardar_cita, obtener_citas, cancelar_cita
from razonamiento import MotorRazonamiento
from planificador import Planificador
from actuador import Actuador
from aprendizaje import ModuloAprendizaje

class Agente:
    def __init__(self, telefono_usuario: str = None):
        self.telefono_usuario = telefono_usuario
        self.percepcion = ModuloPercepcion()
        self.mcp = MemoriaCortoPlazo(capacidad=10)
        self.mlp = MemoriaLargoPlazo()
        self.herramientas = CajaDeHerramientas()
        # Registrar herramientas
        self.herramientas.registrar("consultar_horarios", consultar_horarios, "Devuelve lista de horarios")
        self.herramientas.registrar("guardar_cita", guardar_cita, "Guarda una cita")
        self.herramientas.registrar("obtener_citas", obtener_citas, "Obtiene citas del paciente")
        self.herramientas.registrar("cancelar_cita", cancelar_cita, "Cancela una cita por ID")
        self.razonador = MotorRazonamiento(self.herramientas)
        self.planificador = Planificador()
        self.actuador = Actuador(self.herramientas, self.mcp, self.mlp)
        self.aprendizaje = ModuloAprendizaje()
        
        # Estado para el diálogo de agendar cita
        self.estado_cita = None  # Puede ser None, "esperando_fecha", "esperando_nombre"
        self.cita_temp = {}  # Almacena fecha, hora mientras espera nombre
    
    def procesar_mensaje(self, mensaje_usuario: str) -> str:
        # 1. Percibir
        percepcion = self.percepcion.percibir(mensaje_usuario)
        self.mcp.agregar("usuario", mensaje_usuario)
        
        # 2. Manejar el estado de diálogo para agendar cita
        if self.estado_cita == "esperando_fecha":
            # El usuario envió una fecha/hora
            fecha_hora = mensaje_usuario.strip()
            # Intentar parsear fecha y hora (puede ser "2026-08-20 12:00" o "2026/08/20 12:00")
            import re
            patron = re.compile(r'(\d{4})[/-](\d{1,2})[/-](\d{1,2})\s+(\d{1,2}):(\d{2})')
            match = patron.search(fecha_hora)
            if match:
                año, mes, dia, hora, minuto = match.groups()
                self.cita_temp["fecha"] = f"{año}-{int(mes):02d}-{int(dia):02d}"
                self.cita_temp["hora"] = f"{int(hora):02d}:{minuto}"
                self.estado_cita = "esperando_nombre"
                respuesta = f"📅 Perfecto, cita para el {self.cita_temp['fecha']} a las {self.cita_temp['hora']}. Por favor, dime tu nombre completo."
            else:
                respuesta = "❌ No entendí la fecha y hora. Usa el formato: 2026-08-20 12:00"
            self.mcp.agregar("agente", respuesta)
            return respuesta
        
        elif self.estado_cita == "esperando_nombre":
            nombre = mensaje_usuario.strip()
            if nombre:
                # Guardar cita
                resultado = guardar_cita(
                    nombre=nombre,
                    fecha=self.cita_temp["fecha"],
                    hora=self.cita_temp["hora"],
                    telefono=self.telefono_usuario or "wasapear_user"
                )
                self.estado_cita = None
                self.cita_temp = {}
                respuesta = f"✅ {resultado['mensaje']}"
                self.mcp.agregar("agente", respuesta)
                return respuesta
            else:
                respuesta = "Por favor, dime tu nombre completo."
                self.mcp.agregar("agente", respuesta)
                return respuesta
        
        # 3. Si no hay estado pendiente, procesar intención normal
        decision = self.razonador.razonar(percepcion, self.mcp, self.mlp)
        
        # Si la decisión es agendar cita y no tenemos fecha/hora, cambiar estado
        if decision.tipo == "responder" and "Para agendar una cita" in decision.contenido:
            self.estado_cita = "esperando_fecha"
            respuesta = decision.contenido
        else:
            # Ejecutar plan normal
            plan = self.planificador.planificar(decision)
            for paso in plan:
                self.actuador.ejecutar(paso)
                self.aprendizaje.registrar(paso)
            respuesta = self.actuador.obtener_respuesta()
        
        if respuesta:
            self.mcp.agregar("agente", respuesta)
        return respuesta