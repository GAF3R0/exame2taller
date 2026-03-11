import asyncio
import aio_pika
import json
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from infrastructure.sqlite_repository import SQLiteRepository
from domain.user import Doctor

async def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
    db_path = os.path.join(base_dir, "usuarios.db")
    
    repo = SQLiteRepository(db_path) 
    
    try:
        connection = await aio_pika.connect_robust("amqp://guest:guest@localhost/")
    except Exception as e:
        print(f" [!] Error: {e}")
        return

    async with connection:
        channel = await connection.channel()
        queue = await channel.declare_queue("citaskey", durable=True)
        
        print(f" [*] Worker iniciado.")
        
        async with queue.iterator() as queue_iter:
            async for message in queue_iter:
                async with message.process():
                    body = message.body.decode()
                    data = json.loads(body)
                    
                    doctor = Doctor(
                        doc_name=data.get('doc_name'), 
                        doc_especialidad=data.get('doc_especialidad'), 
                        fecha_registro=data.get('fecha_registro'),
                        action=data.get('action', 'create')
                    )

                    if not doctor.doc_name:
                        continue
                    
                    if doctor.action == "create": 
                        repo.save(doctor)
                    elif doctor.action == "update": 
                        repo.update(doctor)
                    elif doctor.action == "delete": 
                        repo.delete(doctor.doc_name)
                    
                    print(f" [OK] {doctor.action.upper()}: {doctor.doc_name}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass