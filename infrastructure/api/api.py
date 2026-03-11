from fastapi import FastAPI
import sqlite3
import os
from infrastructure.rabbit_adapter import RabbitMQAdapter
from application.user_service import DoctorApplicationService

app = FastAPI(title="Sistema de Citas Médicas - Hexagonal")


service = DoctorApplicationService(bus_port=RabbitMQAdapter())


BASE_DIR = "/home/Examen/Examenrabbitmq"
DB_PATH = os.path.join(BASE_DIR, "usuarios.db")

@app.post("/appointments/")
async def create_appointment(doc_name: str, doc_especialidad: str, fecha_registro: str, action: str = "create"):
    """
    Recibe la cita y la envía a la cola de RabbitMQ de forma asíncrona.
    """
    await service.execute_doctor_action(doc_name, doc_especialidad, fecha_registro, action)
    return {"status": f"Acción '{action}' enviada a la cola para el Dr. {doc_name}"}

@app.get("/appointments/")
async def list_appointments():
    """
    Consulta directa a la base de datos para ver los resultados procesados por el Worker.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM cita")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        return {"error": "Base de datos no encontrada o vacía", "details": str(e)}