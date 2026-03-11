import aio_pika, json
from domain.ports import MessageBusPort
from domain.user import Doctor

class RabbitMQAdapter(MessageBusPort):
    async def publish_event(self, doctor: Doctor):
        # Conexión robusta a RabbitMQ
        connection = await aio_pika.connect_robust("amqp://guest:guest@localhost/")
        
        async with connection:
            channel = await connection.channel()
            
            payload = {
                "action": doctor.action, 
                "doc_name": doctor.doc_name, 
                "doc_especialidad": doctor.doc_especialidad, 
                "fecha_registro": doctor.fecha_registro 
            }
            
            await channel.default_exchange.publish(
                aio_pika.Message(body=json.dumps(payload).encode()),
                routing_key="citaskey"
            )
            print(f" [v] Evento '{doctor.action}' publicado para el Dr. {doctor.doc_name}")