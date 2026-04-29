import sqlite3
import json
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict

class Database:
    """Database management for weather dashboard"""
    
    def __init__(self, db_path: str = 'weather_dashboard.db'):
        self.db_path = db_path
        self.init_db()
    
    def init_db(self):
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Weather data table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                country TEXT,
                latitude REAL,
                longitude REAL,
                temperature REAL,
                feels_like REAL,
                humidity INTEGER,
                pressure INTEGER,
                wind_speed REAL,
                wind_direction INTEGER,
                cloudiness INTEGER,
                description TEXT,
                main_condition TEXT,
                uv_index REAL,
                visibility INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Forecast data table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS forecast_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                forecast_time DATETIME,
                temperature REAL,
                feels_like REAL,
                humidity INTEGER,
                description TEXT,
                main_condition TEXT,
                wind_speed REAL,
                rain_probability REAL,
                rain_volume REAL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Favorites table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS favorites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL UNIQUE,
                country TEXT,
                latitude REAL,
                longitude REAL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # User settings table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT NOT NULL UNIQUE,
                value TEXT,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Alerts table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                alert_type TEXT,
                description TEXT,
                severity TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                is_read BOOLEAN DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_weather_data(self, data: Dict):
        """Save weather data to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO weather_data 
            (city, country, latitude, longitude, temperature, feels_like, humidity, 
             pressure, wind_speed, wind_direction, cloudiness, description, main_condition, 
             uv_index, visibility)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('city'),
            data.get('country'),
            data.get('latitude'),
            data.get('longitude'),
            data.get('temperature'),
            data.get('feels_like'),
            data.get('humidity'),
            data.get('pressure'),
            data.get('wind_speed'),
            data.get('wind_direction'),
            data.get('cloudiness'),
            data.get('description'),
            data.get('main_condition'),
            data.get('uv_index'),
            data.get('visibility')
        ))
        
        conn.commit()
        conn.close()
    
    def get_latest_weather(self, city: str) -> Optional[Dict]:
        """Get latest weather data for a city"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM weather_data WHERE city = ? ORDER BY timestamp DESC LIMIT 1
        ''', (city,))
        
        result = cursor.fetchone()
        conn.close()
        
        return result
    
    def save_favorite(self, city: str, country: str, lat: float, lon: float):
        """Save favorite location"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO favorites (city, country, latitude, longitude)
                VALUES (?, ?, ?, ?)
            ''', (city, country, lat, lon))
            conn.commit()
        except sqlite3.IntegrityError:
            pass  # Already exists
        finally:
            conn.close()
    
    def get_favorites(self) -> List[Dict]:
        """Get all favorite locations"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT city, country, latitude, longitude FROM favorites')
        results = cursor.fetchall()
        conn.close()
        
        return [{'city': r[0], 'country': r[1], 'latitude': r[2], 'longitude': r[3]} 
                for r in results]
    
    def save_setting(self, key: str, value: str):
        """Save user setting"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO user_settings (key, value)
            VALUES (?, ?)
        ''', (key, value))
        
        conn.commit()
        conn.close()
    
    def get_setting(self, key: str) -> Optional[str]:
        """Get user setting"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT value FROM user_settings WHERE key = ?', (key,))
        result = cursor.fetchone()
        conn.close()
        
        return result[0] if result else None
    
    def save_alert(self, city: str, alert_type: str, description: str, severity: str):
        """Save weather alert"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO alerts (city, alert_type, description, severity)
            VALUES (?, ?, ?, ?)
        ''', (city, alert_type, description, severity))
        
        conn.commit()
        conn.close()
    
    def get_unread_alerts(self) -> List[Dict]:
        """Get unread weather alerts"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT city, alert_type, description, severity, created_at 
            FROM alerts WHERE is_read = 0 ORDER BY created_at DESC
        ''')
        
        results = cursor.fetchall()
        conn.close()
        
        return [{
            'city': r[0],
            'type': r[1],
            'description': r[2],
            'severity': r[3],
            'time': r[4]
        } for r in results]
