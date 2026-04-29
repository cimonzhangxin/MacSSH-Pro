from typing import Optional
from datetime import datetime

class WeatherData:
    """Weather data model"""
    
    def __init__(
        self,
        city: str,
        country: str,
        temperature: float,
        feels_like: float,
        humidity: int,
        pressure: int,
        wind_speed: float,
        description: str,
        main_condition: str,
        latitude: float = None,
        longitude: float = None,
        timestamp: datetime = None
    ):
        self.city = city
        self.country = country
        self.temperature = temperature
        self.feels_like = feels_like
        self.humidity = humidity
        self.pressure = pressure
        self.wind_speed = wind_speed
        self.description = description
        self.main_condition = main_condition
        self.latitude = latitude
        self.longitude = longitude
        self.timestamp = timestamp or datetime.now()
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'city': self.city,
            'country': self.country,
            'temperature': self.temperature,
            'feels_like': self.feels_like,
            'humidity': self.humidity,
            'pressure': self.pressure,
            'wind_speed': self.wind_speed,
            'description': self.description,
            'main_condition': self.main_condition,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'timestamp': self.timestamp.isoformat()
        }
