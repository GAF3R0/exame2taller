from domain.user import Doctor
from domain.ports import MessageBusPort

class DoctorApplicationService:
    def __init__(self, bus_port: MessageBusPort):
        self.bus_port = bus_port

    async def execute_doctor_action(self, doc_name: str, doc_especialidad: str, fecha_registro: str, action: str):
      
        doctor = Doctor(
            doc_name=doc_name, 
            doc_especialidad=doc_especialidad, 
            fecha_registro=fecha_registro, 
            action=action
        )
        
        await self.bus_port.publish_event(doctor)