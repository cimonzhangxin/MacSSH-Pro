import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
OPENWEATHERMAP_API_KEY = os.getenv('OPENWEATHERMAP_API_KEY', '')
OPENWEATHERMAP_BASE_URL = 'https://api.openweathermap.org'

# Application Settings
DEFAULT_CITY = os.getenv('DEFAULT_CITY', 'London')
DEFAULT_UNITS = os.getenv('DEFAULT_UNITS', 'metric')
DEFAULT_LANGUAGE = os.getenv('DEFAULT_LANGUAGE', 'en')

# Database
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///weather_dashboard.db')

# Cache Settings
CACHE_DURATION = 600  # 10 minutes in seconds
CACHE_MAX_SIZE = 100  # Maximum cached items

# Update Intervals
WEATHER_UPDATE_INTERVAL = 300  # 5 minutes
FORECAST_UPDATE_INTERVAL = 3600  # 1 hour

# API Rate Limiting
API_CALLS_PER_MINUTE = 60
API_CALLS_PER_DAY = 1000

# UI Settings
THEME = os.getenv('THEME', 'dark')
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900

# Weather Constants
WEATHER_CONDITIONS = {
    'Clear': '☀️',
    'Clouds': '☁️',
    'Rain': '🌧️',
    'Snow': '❄️',
    'Thunderstorm': '⛈️',
    'Mist': '🌫️',
    'Smoke': '💨',
    'Haze': '🌫️',
    'Dust': '🌪️',
    'Fog': '🌫️',
    'Sand': '🏜️',
    'Ash': '🌋',
    'Squall': '💨',
    'Tornado': '🌪️',
}

# Temperature Units
TEMP_UNITS = {
    'metric': {'symbol': '°C', 'speed': 'm/s'},
    'imperial': {'symbol': '°F', 'speed': 'mph'},
    'standard': {'symbol': 'K', 'speed': 'm/s'}
}

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = 'weather_dashboard.log'
