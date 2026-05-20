import sqlite3
from datetime import datetime

DB_PATH = "citas.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS citas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telefono TEXT NOT NULL,
            nombre TEXT NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def guardar_cita_db(telefono: str, nombre: str, fecha: str, hora: str) -> int:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO citas (telefono, nombre, fecha, hora, created_at) VALUES (?, ?, ?, ?, ?)",
        (telefono, nombre, fecha, hora, datetime.now().isoformat())
    )
    conn.commit()
    cita_id = cursor.lastrowid
    conn.close()
    return cita_id

def obtener_citas_por_telefono_db(telefono: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, nombre, fecha, hora FROM citas WHERE telefono = ? ORDER BY fecha, hora",
        (telefono,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "nombre": r[1], "fecha": r[2], "hora": r[3]} for r in rows]

def cancelar_cita_db(cita_id: int, telefono: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM citas WHERE id = ? AND telefono = ?", (cita_id, telefono))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted