from dataclasses import dataclass
from typing import Optional

@dataclass
class Doctor:
    doc_name: str
    doc_especialidad: Optional[str] = None
    fecha_registro: Optional[str] = None
    action: Optional[str] = None # 'create', 'update', 'delete'