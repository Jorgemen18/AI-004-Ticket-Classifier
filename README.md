# 🎫 AI-004: Ticket Classifier API

Una API RESTful construida con **FastAPI** y potenciada por **Azure OpenAI** que actúa como un sistema de triaje inteligente para Service Desk. Recibe descripciones de problemas de usuarios en lenguaje natural y devuelve un JSON estrictamente estructurado con la clasificación, prioridad y asignación correcta del ticket.

## 📸 Demostración (Swagger UI)

*(Aquí puedes ver la interfaz interactiva de la API recibiendo un ticket de urgencia).*
[INSERTA TU IMAGEN DE SWAGGER AQUÍ]

## 🛠️ Tecnologías y Herramientas

*   **FastAPI:** Framework web moderno y de alto rendimiento.
*   **Uvicorn:** Servidor ASGI para correr la aplicación.
*   **Pydantic:** Validación estricta de datos (garantizando entradas y salidas perfectas).
*   **Azure OpenAI (GPT):** Motor de Inteligencia Artificial configurado en modo `json_object`.
*   **Python 3.x:** Lenguaje base.

## 🏗️ Arquitectura Modular

El proyecto está diseñado bajo los principios de separación de responsabilidades, preparándolo para entornos de producción escalables:

*   `main.py`: Director de orquesta y definición de endpoints web.
*   `config.py`: Centralización segura de variables de entorno y credenciales.
*   `services/azure_service.py`: Lógica aislada de conexión con los modelos de lenguaje de Microsoft Azure.
*   `prompts/classification.py`: "Cerebro" del sistema donde reside el Prompt Engineering y la definición de esquemas de datos.

## 🚀 Cómo funciona

1. El usuario o sistema externo envía un texto (ej. *"Olvidé mi contraseña del sistema de contabilidad y hoy es cierre de mes"*).
2. La API valida la carga útil y se comunica con Azure.
3. El modelo analiza el contexto, la urgencia y el impacto.
4. Se devuelve un objeto JSON listo para ser consumido por un sistema de tickets (como osTicket, Jira o ServiceNow).

**Ejemplo de Respuesta JSON:**

<img width="938" height="888" alt="Captura de pantalla 2026-07-27 183423" src="https://github.com/user-attachments/assets/26c2667f-f533-406e-9200-1fa1c1ccf7b3" />
<img width="895" height="915" alt="Captura de pantalla 2026-07-27 183351" src="https://github.com/user-attachments/assets/b24129ea-512b-4fe2-85b1-bfbd14d15ad0" />
