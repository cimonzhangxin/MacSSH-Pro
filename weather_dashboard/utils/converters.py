def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def kelvin_to_celsius(kelvin: float) -> float:
    """Convert Kelvin to Celsius"""
    return kelvin - 273.15

def ms_to_kmh(ms: float) -> float:
    """Convert m/s to km/h"""
    return ms * 3.6

def ms_to_mph(ms: float) -> float:
    """Convert m/s to mph"""
    return ms * 2.237

def hpa_to_mmhg(hpa: float) -> float:
    """Convert hPa to mmHg"""
    return hpa * 0.750062
