from abc import ABC, abstractmethod
from .user import Doctor

class MessageBusPort(ABC):
    @abstractmethod
    async def publish_event(self, doctor: Doctor):
        pass

class DocRepositoryPort(ABC):
    @abstractmethod
    def save(self, doctor: Doctor): pass
    
    @abstractmethod
    def update(self, doctor: Doctor): pass
    
    @abstractmethod
    def delete(self, doc_name: str): pass