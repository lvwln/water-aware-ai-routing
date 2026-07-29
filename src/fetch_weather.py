import requests

def get_live_temperature(lat, lon):
    """
    Fetches the current outdoor temperature (°C) for a given location
    using the free Open-Meteo Weather API.
    """
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return response.json()["current_weather"]["temperature"]
    except Exception as e:
        print(f"⚠️ Weather API warning for ({lat}, {lon}): {e}")
    
    # Fallback default temperature (°C) if network fails
    return 25.0