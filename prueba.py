from google import genai
from datetime import date
from google.genai import types
from agente import consultar_clima, crear_recordatorio, recordatorios

client = genai.Client()

chat = client.chats.create(
    model="gemini-3.1-flash-lite",
    config=types.GenerateContentConfig(
        tools=[consultar_clima, crear_recordatorio],
        system_instruction=f"Hoy es {date.today()}. Responde en español.",
    ),
)

respuesta = chat.send_message(
    "Si mañana llueve en Córdoba, Argentina, recuérdame a las 8 llevar paraguas"
)

print(respuesta.text)
print(recordatorios)