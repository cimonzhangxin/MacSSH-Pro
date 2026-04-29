from typing import Optional

class Location:
    """Location data model"""
    
    def __init__(
        self,
        city: str,
        country: str,
        latitude: float,
        longitude: float,
        is_favorite: bool = False
    ):
        self.city = city
        self.country = country
        self.latitude = latitude
        self.longitude = longitude
        self.is_favorite = is_favorite
    
    def __str__(self) -> str:
        return f"{self.city}, {self.country}"
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'city': self.city,
            'country': self.country,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'is_favorite': self.is_favorite
        }
