import requests

def coord_by_city(name):
    resp = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={
            "name": name, 
            "count": 1,
            "language": "ru"
        }
    )

    if not resp.ok:
        return

    try:
        data = resp.json()
    except requests.JSONDecodeError:
        return

    if "results" not in data:
        return

    if len(data["results"]) < 1:
        return

    city_data = data["results"][0]
    
    return city_data["latitude"], city_data["longitude"], 


def weather_by_coords(lat, lon):
    resp = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m"
        }
    )

    if not resp.ok:
        return

    try:
        data = resp.json()
    except requests.JSONDecodeError:
        return

    if "current" not in data or "current_units" not in data:
        return

    return {
        "temp": data["current"]["temperature_2m"],
        "temp_unit": data["current_units"]["temperature_2m"]
    }

def get_first_arg(message_text):
    parts = message_text.split(" ", maxsplit=1)
    if len(parts) < 2:
        return
    return parts[1]
