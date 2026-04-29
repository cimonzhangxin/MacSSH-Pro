from datetime import datetime
from typing import Optional

class Forecast:
    """Forecast data model"""
    
    def __init__(
        self,
        time: datetime,
        temperature: float,
        feels_like: float,
        humidity: int,
        description: str,
        main_condition: str,
        wind_speed: float,
        rain_probability: float = 0,
        rain_volume: float = 0
    ):
        self.time = time
        self.temperature = temperature
        self.feels_like = feels_like
        self.humidity = humidity
        self.description = description
        self.main_condition = main_condition
        self.wind_speed = wind_speed
        self.rain_probability = rain_probability
        self.rain_volume = rain_volume
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'time': self.time.isoformat(),
            'temperature': self.temperature,
            'feels_like': self.feels_like,
            'humidity': self.humidity,
            'description': self.description,
            'main_condition': self.main_condition,
            'wind_speed': self.wind_speed,
            'rain_probability': self.rain_probability,
            'rain_volume': self.rain_volume
        }
