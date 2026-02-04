import requests

CITY_COORDINATES = {
    "Mumbai": {"lat": 19.0760, "lon": 72.8777},
    "Delhi": {"lat": 28.7041, "lon": 77.1025},
    "Bangalore": {"lat": 12.9716, "lon": 77.5946},
    "Hyderabad": {"lat": 17.3850, "lon": 78.4867},
    "London": {"lat": 51.5074, "lon": -0.1278},
    "New York": {"lat": 40.7128, "lon": -74.0060}
}

def get_weather(city_name: str):
    """
    Fetches the current temperature for a given city using Open-Meteo API.
    Supported cities: Mumbai, Delhi, Bangalore, Hyderabad, London, New York.
    """
    city_coords = CITY_COORDINATES.get(city_name)
    
    if not city_coords:
        return f"Error: City '{city_name}' not found in supported list."

    lat = city_coords["lat"]
    lon = city_coords["lon"]
    
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        current_weather = data.get("current_weather", {})
        temperature = current_weather.get("temperature")
        return f"The current temperature in {city_name} is {temperature}°C."
    except Exception as e:
        return f"Error fetching weather: {str(e)}"
