# Weather Dashboard

A comprehensive weather dashboard application that fetches real-time weather data from multiple public APIs.

## Features

### 🌡️ Core Weather Features
- Real-time weather data from OpenWeatherMap API
- Current conditions (temperature, humidity, wind speed, pressure)
- 5-day weather forecast
- Hourly forecast (3-hour intervals)
- Multiple location support
- Weather alerts and warnings
- Air quality index (AQI)
- UV index information

### 📊 Dashboard Features
- Interactive weather map visualization
- Multi-city weather comparison
- Historical weather data
- Detailed weather charts and graphs
- Severe weather notifications
- Customizable weather widgets
- Weather statistics and trends

### 🎨 UI/UX Features
- Modern PyQt5 interface
- Multiple theme support (Dark, Light, Monokai, Dracula)
- Responsive dashboard layout
- Weather condition icons and animations
- Real-time data refresh
- Search functionality
- Favorites/bookmarks

### ⚙️ System Features
- SQLite database for caching
- Local storage for settings
- API rate limiting and error handling
- Data refresh scheduling
- Offline mode support
- Configuration management

## Installation

```bash
git clone https://github.com/yourusername/weather-dashboard.git
cd weather-dashboard
pip install -r requirements.txt
```

## Configuration

1. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Create a `.env` file in the project root:

```
OPENWEATHERMAP_API_KEY=your_api_key_here
DEFAULT_CITY=London
DEFAULT_UNITS=metric
```

## Usage

```bash
python3 main.py
```

## Project Structure

```
weather-dashboard/
├── main.py                          # Main entry point
├── requirements.txt                 # Dependencies
├── .env.example                     # Environment variables template
├── config.py                        # Configuration management
├── database.py                      # Database operations
│
├── api/                             # API Integration
│   ├── __init__.py
│   ├── weather_api.py               # OpenWeatherMap API client
│   ├── geocoding_api.py             # Geocoding service
│   └── data_cache.py                # API response caching
│
├── models/                          # Data Models
│   ├── __init__.py
│   ├── weather.py                   # Weather data models
│   ├── location.py                  # Location models
│   └── forecast.py                  # Forecast models
│
├── ui/                              # User Interface
│   ├── __init__.py
│   ├── main_window.py               # Main window
│   ├── dashboard.py                 # Dashboard widget
│   ├── weather_card.py              # Weather display cards
│   ├── charts.py                    # Charts and graphs
│   ├── search_widget.py             # Location search
│   ├── settings_dialog.py           # Settings panel
│   ├── themes.py                    # Theme management
│   └── styles.py                    # CSS styles
│
├── services/                        # Business Logic
│   ├── __init__.py
│   ├── weather_service.py           # Weather data service
│   ├── location_service.py          # Location management
│   ├── notification_service.py      # Alert notifications
│   └── data_analyzer.py             # Data analysis
│
├── utils/                           # Utilities
│   ├── __init__.py
│   ├── validators.py                # Input validation
│   ├── converters.py                # Unit conversion
│   ├── logger.py                    # Logging setup
│   └── constants.py                 # Constants
│
├── resources/                       # Resources
│   ├── icons/                       # Weather icons
│   ├── images/                      # Images
│   └── data/                        # Static data
│
└── tests/                           # Unit tests
    ├── __init__.py
    ├── test_api.py
    ├── test_models.py
    └── test_services.py
```

## Dependencies

- PyQt5: GUI framework
- requests: HTTP client
- python-dotenv: Environment variables
- matplotlib: Data visualization
- pyqtgraph: Real-time plotting
- SQLAlchemy: Database ORM
- Pillow: Image processing

## API Reference

This application uses the [OpenWeatherMap API](https://openweathermap.org/api)

### Endpoints Used
- Current Weather
- 5 Day / 3 Hour Forecast
- Air Pollution API
- UV Index API
- Geocoding API

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
