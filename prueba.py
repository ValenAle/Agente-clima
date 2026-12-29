from google import genai
from datetime import date
from google.genai import types
from google.genai import errors
from agente import consultar_clima, crear_recordatorio, listar_recordatorios, recordatorios

client = genai.Client()

chat = client.chats.create(
    model="gemini-3.1-flash-lite",
    config=types.GenerateContentConfig(
        tools=[consultar_clima, crear_recordatorio, listar_recordatorios],
        system_instruction=f"Hoy es {date.today()}. Responde en español.",
    ),
)

while True:
    try:
        mensaje = input("Tú: ")
        if mensaje == "salir":
            break

        respuesta = chat.send_message(mensaje)
        print("Agente:", respuesta.text)
    except errors.APIError as e:
        print("No pude resolver tu consulta. Código de error:", e.code)