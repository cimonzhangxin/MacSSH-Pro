import requests
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from config import (
    OPENWEATHERMAP_API_KEY,
    OPENWEATHERMAP_BASE_URL,
    CACHE_DURATION,
    DEFAULT_UNITS,
    DEFAULT_LANGUAGE
)
from utils.logger import get_logger

logger = get_logger(__name__)

class WeatherCache:
    """Simple in-memory cache for API responses"""
    
    def __init__(self, duration: int = CACHE_DURATION):
        self.cache = {}
        self.duration = duration
    
    def get(self, key: str) -> Optional[Dict]:
        """Get cached data"""
        if key in self.cache:
            data, timestamp = self.cache[key]
            if time.time() - timestamp < self.duration:
                return data
            else:
                del self.cache[key]
        return None
    
    def set(self, key: str, data: Dict):
        """Set cache data"""
        self.cache[key] = (data, time.time())
    
    def clear(self):
        """Clear all cache"""
        self.cache.clear()

class WeatherAPI:
    """OpenWeatherMap API Client"""
    
    def __init__(self):
        self.api_key = OPENWEATHERMAP_API_KEY
        self.base_url = OPENWEATHERMAP_BASE_URL
        self.cache = WeatherCache()
        
        if not self.api_key:
            logger.warning("OpenWeatherMap API key not configured")
    
    def get_current_weather(self, city: str, units: str = DEFAULT_UNITS) -> Optional[Dict]:
        """Get current weather for a city"""
        cache_key = f"weather_{city}_{units}"
        
        # Check cache
        cached_data = self.cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            url = f"{self.base_url}/data/2.5/weather"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': units,
                'lang': DEFAULT_LANGUAGE
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            weather_data = self._parse_weather_response(data)
            
            # Cache the result
            self.cache.set(cache_key, weather_data)
            
            return weather_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching weather for {city}: {str(e)}")
            return None
    
    def get_forecast(self, city: str, units: str = DEFAULT_UNITS) -> Optional[List[Dict]]:
        """Get 5-day forecast for a city"""
        cache_key = f"forecast_{city}_{units}"
        
        cached_data = self.cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            url = f"{self.base_url}/data/2.5/forecast"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': units,
                'lang': DEFAULT_LANGUAGE
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            forecast_data = self._parse_forecast_response(data)
            
            self.cache.set(cache_key, forecast_data)
            
            return forecast_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching forecast for {city}: {str(e)}")
            return None
    
    def get_air_quality(self, lat: float, lon: float) -> Optional[Dict]:
        """Get air quality data"""
        cache_key = f"aqi_{lat}_{lon}"
        
        cached_data = self.cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            url = f"{self.base_url}/data/2.5/air_pollution"
            params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            aqi_data = self._parse_aqi_response(data)
            
            self.cache.set(cache_key, aqi_data)
            
            return aqi_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching air quality: {str(e)}")
            return None
    
    def get_uv_index(self, lat: float, lon: float) -> Optional[Dict]:
        """Get UV index"""
        cache_key = f"uvi_{lat}_{lon}"
        
        cached_data = self.cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            url = f"{self.base_url}/data/2.5/uvi"
            params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            uv_data = {
                'index': data.get('value', 0),
                'risk': self._get_uv_risk(data.get('value', 0))
            }
            
            self.cache.set(cache_key, uv_data)
            
            return uv_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching UV index: {str(e)}")
            return None
    
    def _parse_weather_response(self, data: Dict) -> Dict:
        """Parse weather API response"""
        return {
            'city': data.get('name'),
            'country': data.get('sys', {}).get('country'),
            'latitude': data.get('coord', {}).get('lat'),
            'longitude': data.get('coord', {}).get('lon'),
            'temperature': data.get('main', {}).get('temp'),
            'feels_like': data.get('main', {}).get('feels_like'),
            'temp_min': data.get('main', {}).get('temp_min'),
            'temp_max': data.get('main', {}).get('temp_max'),
            'pressure': data.get('main', {}).get('pressure'),
            'humidity': data.get('main', {}).get('humidity'),
            'visibility': data.get('visibility'),
            'wind_speed': data.get('wind', {}).get('speed'),
            'wind_direction': data.get('wind', {}).get('deg'),
            'wind_gust': data.get('wind', {}).get('gust'),
            'cloudiness': data.get('clouds', {}).get('all'),
            'description': data.get('weather', [{}])[0].get('description'),
            'main_condition': data.get('weather', [{}])[0].get('main'),
            'rain': data.get('rain', {}).get('1h', 0),
            'snow': data.get('snow', {}).get('1h', 0),
            'sunrise': data.get('sys', {}).get('sunrise'),
            'sunset': data.get('sys', {}).get('sunset'),
            'timestamp': datetime.now().isoformat()
        }
    
    def _parse_forecast_response(self, data: Dict) -> List[Dict]:
        """Parse forecast API response"""
        forecasts = []
        for item in data.get('list', []):
            forecasts.append({
                'time': item.get('dt'),
                'temperature': item.get('main', {}).get('temp'),
                'feels_like': item.get('main', {}).get('feels_like'),
                'humidity': item.get('main', {}).get('humidity'),
                'description': item.get('weather', [{}])[0].get('description'),
                'main_condition': item.get('weather', [{}])[0].get('main'),
                'wind_speed': item.get('wind', {}).get('speed'),
                'rain_probability': item.get('pop', 0),
                'rain_volume': item.get('rain', {}).get('3h', 0),
                'pressure': item.get('main', {}).get('pressure')
            })
        return forecasts
    
    def _parse_aqi_response(self, data: Dict) -> Dict:
        """Parse air quality API response"""
        aqi = data.get('list', [{}])[0].get('main', {}).get('aqi', 0)
        components = data.get('list', [{}])[0].get('components', {})
        
        return {
            'aqi': aqi,
            'aqi_label': self._get_aqi_label(aqi),
            'pm25': components.get('pm2_5'),
            'pm10': components.get('pm10'),
            'no2': components.get('no2'),
            'o3': components.get('o3'),
            'so2': components.get('so2'),
            'co': components.get('co')
        }
    
    def _get_aqi_label(self, aqi: int) -> str:
        """Convert AQI index to label"""
        labels = {
            1: 'Good',
            2: 'Fair',
            3: 'Moderate',
            4: 'Poor',
            5: 'Very Poor'
        }
        return labels.get(aqi, 'Unknown')
    
    def _get_uv_risk(self, uvi: float) -> str:
        """Convert UV index to risk level"""
        if uvi < 3:
            return 'Low'
        elif uvi < 6:
            return 'Moderate'
        elif uvi < 8:
            return 'High'
        elif uvi < 11:
            return 'Very High'
        else:
            return 'Extreme'
