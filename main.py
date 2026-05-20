from fastapi import FastAPI, Request, Form
from fastapi.middleware.cors import CORSMiddleware
from twilio.twiml.messaging_response import MessagingResponse
from agente import Agente
import uvicorn
from database import init_db
 
app = FastAPI()
init_db() 
#  HABILITAR CORS para que el frontend pueda llamar a la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción cambia a tu dominio
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Diccionario para mantener agentes por número de teléfono (sesión)
agentes_activos = {}

#  NUEVO ENDPOINT para el frontend Wasapear
@app.post("/chat")
async def chat_json(request: Request):
    data = await request.json()
    mensaje = data.get("message", "")
    telefono = data.get("phone", "wasapear_user")
    
    if not mensaje:
        return {"response": "No enviaste ningún mensaje."}
    
    # Obtener o crear agente para este teléfono
    if telefono not in agentes_activos:
        agentes_activos[telefono] = Agente(telefono_usuario=telefono)
    
    agente = agentes_activos[telefono]
    respuesta = agente.procesar_mensaje(mensaje)
    
    return {"response": respuesta}

# Endpoint original de Twilio (para cuando lo usemos)
@app.post("/webhook")
async def webhook_whatsapp(
    request: Request,
    Body: str = Form(None),
    From: str = Form(None),
):
    form = await request.form()
    mensaje = form.get("Body", "")
    numero = form.get("From", "").replace("whatsapp:", "")
    
    if not mensaje:
        return "OK"
    
    if numero not in agentes_activos:
        agentes_activos[numero] = Agente(telefono_usuario=numero)
    
    agente = agentes_activos[numero]
    respuesta = agente.procesar_mensaje(mensaje)
    
    resp = MessagingResponse()
    resp.message(respuesta)
    return str(resp)

@app.get("/")
def home():
    return {"status": "Chatbot IA funcionando - Wasapear listo"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)