""" # servidor_citas_mcp.py
import os
from mcp.server import Server
# from mcp.server.stdio import stdio_server
from mcp import types
import json

from herramientas import consultar_horarios, guardar_cita

app = Server("citas-medicas")

@app.list_tools()
async def list_tools():
    return [
        types.Tool(
            name="consultar_horarios",
            description="Devuelve lista de horarios disponibles para una fecha",
            inputSchema={
                "type": "object",
                "properties": {
                    "fecha": {"type": "string", "description": "Fecha en YYYY-MM-DD"}
                }
            }
        ),
        types.Tool(
            name="guardar_cita",
            description="Guarda una cita en la base de datos",
            inputSchema={
                "type": "object",
                "properties": {
                    "nombre": {"type": "string"},
                    "fecha": {"type": "string"},
                    "hora": {"type": "string"},
                    "telefono": {"type": "string"}
                },
                "required": ["nombre", "fecha", "hora", "telefono"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "consultar_horarios":
        resultado = consultar_horarios(arguments.get("fecha"))
        return [types.TextContent(type="text", text=str(resultado))]
    elif name == "guardar_cita":
        resultado = guardar_cita(**arguments)
        return [types.TextContent(type="text", text=json.dumps(resultado))]
    else:
        return [types.TextContent(type="text", text="Herramienta desconocida")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
     """