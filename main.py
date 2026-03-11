import uvicorn
import os
import sys

# Añadimos la ruta actual al path para evitar errores de "ModuleNotFoundError"
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from infrastructure.api.api import app

if __name__ == "__main__":
    print("--- Iniciando API en Arquitectura Hexagonal ---")
    # Ejecutamos uvicorn apuntando a la instancia de la app
    uvicorn.run(
        "infrastructure.api.api:app", 
        host="127.0.0.1", 
        port=8000, 
        reload=True
    )