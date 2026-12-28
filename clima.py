import requests

respuesta = requests.get("https://geocoding-api.open-meteo.com/v1/search",
                          params={"name": "Cordoba", "count": 1, "countryCode": "AR"},
                        )

datos = respuesta.json()
lugar = datos["results"][0]
print(lugar["latitude"], lugar["longitude"])

pronostico = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": lugar["latitude"],
        "longitude": lugar["longitude"],
        "daily": "precipitation_probability_max,temperature_2m_max",
        "timezone": "auto",
    },
).json()

print(pronostico["daily"]["precipitation_probability_max"][1])