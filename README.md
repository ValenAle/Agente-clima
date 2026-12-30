# Agente de IA para clima y recordatorios

Agente en Python que conversa por la terminal, consulta el pronóstico real y crea recordatorios según el resultado. Usa la API de Gemini y [Open-Meteo](https://open-meteo.com/).

## Cómo funciona

El modelo decide qué herramienta usar según lo que se le pide:

| `consultar_clima` | Devuelve la temperatura máxima y la probabilidad de lluvia de una ciudad argentina en una fecha |
| `crear_recordatorio` | Guarda un recordatorio con texto, fecha y hora |
| `listar_recordatorios` | Devuelve los recordatorios guardados |

Los recordatorios se guardan en `recordatorios.json`, así que se conservan entre sesiones.

## Cómo ejecutarlo

Necesitas Python y una clave de [Google AI Studio](https://aistudio.google.com/apikey).

```bash
pip install google-genai requests
```

Define la clave como variable de entorno:

```powershell
# Windows (PowerShell)
$env:GEMINI_API_KEY="tu-clave"
```

```bash
# Mac o Linux
export GEMINI_API_KEY="tu-clave"
```

Y ejecuta:

```bash
python prueba.py
```

Escribe `salir` para terminar.

## Ejemplo

```text
Tú: Hola, mañana en Buenos Aires llueve?
Consultando: 'Buenos Aires' '2026-12-31'
Agente: Para mañana, 31 de diciembre, en Buenos Aires se espera una temperatura máxima de 25.5°C y no hay probabilidad de lluvia. ¡Parece que será un día agradable!
Tú: Puedes hacerme un recordatorio para mañana a las 8 de la mañana de no llevar paraguas?
Agente: ¡Claro que sí! He programado tu recordatorio para mañana, 31 de diciembre, a las 08:00 para que no olvides dejar el paraguas.
```

## Limitaciones y próximos pasos

- Solo busca ciudades de Argentina.
- Los recordatorios se guardan, pero todavía no avisan a la hora indicada.
- Falta manejar los errores de conexión con Open-Meteo.
