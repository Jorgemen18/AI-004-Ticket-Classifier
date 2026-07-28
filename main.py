from fastapi import FastAPI
from pydantic import BaseModel
from services.azure_service import clasificar_ticket_ia

# Inicializamos la API
app = FastAPI(title="Clasificador de Tickets IA", version="1.0")

# Modelo de entrada (Lo que nos va a mandar el sistema externo/usuario)
class TicketInput(BaseModel):
    descripcion: str

# Creamos el endpoint (La "Ruta" web que recibirá los tickets)
@app.post("/clasificar-ticket")
def clasificar(ticket: TicketInput):
    # Usamos nuestro servicio para procesar el texto
    resultado_json = clasificar_ticket_ia(ticket.descripcion)
    
    # FastAPI automáticamente devuelve esto como una respuesta web real
    return resultado_json