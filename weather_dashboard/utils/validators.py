def validate_city(city: str) -> bool:
    """Validate city name"""
    if not city or not isinstance(city, str):
        return False
    return len(city.strip()) > 0

def validate_coordinates(lat: float, lon: float) -> bool:
    """Validate latitude and longitude"""
    try:
        lat = float(lat)
        lon = float(lon)
        return -90 <= lat <= 90 and -180 <= lon <= 180
    except (TypeError, ValueError):
        return False

def validate_temperature(temp: float) -> bool:
    """Validate temperature value"""
    try:
        temp = float(temp)
        return -50 <= temp <= 60  # Reasonable range
    except (TypeError, ValueError):
        return False
