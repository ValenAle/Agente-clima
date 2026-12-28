datos_clima = {
    "buenos aires": {
        "2026-12-24": {"temp_c": 27, "prob_lluvia": 15, "estado": "despejado"},
        "2026-12-25": {"temp_c": 24, "prob_lluvia": 75, "estado": "tormentas"},
    },
    "cordoba": {
        "2026-12-24": {"temp_c": 31, "prob_lluvia": 20, "estado": "algo nublado"},
        "2026-12-25": {"temp_c": 26, "prob_lluvia": 60, "estado": "lluvias aisladas"},
        "2026-12-28": {"temp34": 26, "prob_lluvia": 10, "estado": "despejado"},
    },
}

recordatorios = []

def consultar_clima(ciudad: str, fecha: str):
    """Consulta el clima de una ciudad en una fecha especifica. La fecha va en formato YYYY-MM-DD (ej: '2026-12-25')"""
    print("Consultando:", repr(ciudad), repr(fecha))
    sin_acentos = str.maketrans("áéíóú", "aeiou")
    ciudad_actual = ciudad.split(",")[0].strip().lower().translate(sin_acentos)
    if ciudad_actual not in datos_clima:
        return {"error": "Ciudad no encontrada en la base de datos"}
    if fecha not in datos_clima[ciudad_actual]:
        return {"error": "Fecha no encontrada en la ciudad en la base de datos"}
    return datos_clima[ciudad_actual][fecha]

def crear_recordatorio(texto: str, fecha: str, hora: str):
    """Agrega un recordatorio a la lista de recordatorios. La fecha va en formato YYYY-MM-DD (ej: '2026-12-25') y la hora va en formato 24h HH:MM (ej: '09:00' o '18:30')."""
    recordatorio = {"texto": texto, "fecha": fecha, "hora": hora}
    if recordatorio in recordatorios:
        return {"error": "Recordatorio ya está en la lista"}
    if recordatorio not in recordatorios:
        recordatorios.append(recordatorio)
        return {"mensaje": "Recordatorio agregado", "recordatorio": recordatorio}

