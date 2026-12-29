import requests
import json

recordatorios = []

def consultar_clima(ciudad: str, fecha: str):
    """Consulta el clima de una ciudad en una fecha especifica. La fecha va en formato YYYY-MM-DD (ej: '2026-12-25')"""
    print("Consultando:", repr(ciudad), repr(fecha))
    sin_acentos = str.maketrans("áéíóú", "aeiou")
    ciudad_actual = ciudad.split(",")[0].strip().lower().translate(sin_acentos)

    respuesta = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": ciudad_actual, "count": 1, "countryCode": "AR"},
    )
    datos = respuesta.json()
    if "results" not in datos:
        return {"error": "Ciudad no encontrada"}

    lugar = datos["results"][0]

    pronostico = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lugar["latitude"],
            "longitude": lugar["longitude"],
            "daily": "precipitation_probability_max,temperature_2m_max",
            "timezone": "auto",
        },
    ).json()

    fechas = pronostico["daily"]["time"]
    if fecha not in fechas:
        return {"error": "Fecha no disponible en el pronóstico"}

    posicion = fechas.index(fecha)
    return {
        "ciudad": lugar["name"],
        "fecha": fecha,
        "temp_max_c": pronostico["daily"]["temperature_2m_max"][posicion],
        "prob_lluvia": pronostico["daily"]["precipitation_probability_max"][posicion],
    }

def crear_recordatorio(texto: str, fecha: str, hora: str):
    """Agrega un recordatorio a la lista de recordatorios. La fecha va en formato YYYY-MM-DD (ej: '2026-12-25') y la hora va en formato 24h HH:MM (ej: '09:00' o '18:30')."""
    recordatorio = {"texto": texto, "fecha": fecha, "hora": hora}
    if recordatorio in recordatorios:
        return {"error": "Recordatorio ya está en la lista"}
    if recordatorio not in recordatorios:
        recordatorios.append(recordatorio)
        guardar_recordatorios()
        return {"mensaje": "Recordatorio agregado", "recordatorio": recordatorio}

def listar_recordatorios():
    """Lista todos los recordatorios"""
    return recordatorios

def guardar_recordatorios():
    with open("recordatorios.json", "w", encoding="utf-8") as archivo:
        json.dump(recordatorios, archivo, ensure_ascii=False, indent=2)

def cargar_recordatorios():
    try:
        with open("recordatorios.json", "r", encoding="utf-8") as archivo:
            recordatorios.extend(json.load(archivo))
    except FileNotFoundError:
        print("No existen recordatorios previos.")

cargar_recordatorios()