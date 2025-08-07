"""Travel API services for external integrations."""

import requests
import amadeus
from dataclasses import dataclass
from typing import List, Dict, Optional
from ..utils.config import config


@dataclass
class TravelAPIs:
    """Centralized API client for all travel-related services."""
    
    amadeus_client: amadeus.Client
    rapidapi_key: str
    openweather_key: str
    google_maps_key: str
    
    @classmethod
    def from_config(cls) -> "TravelAPIs":
        """Create TravelAPIs instance from configuration."""
        amadeus_client = amadeus.Client(
            client_id=config.AMADEUS_CLIENT_ID,
            client_secret=config.AMADEUS_CLIENT_SECRET
        )
        
        return cls(
            amadeus_client=amadeus_client,
            rapidapi_key=config.RAPIDAPI_KEY,
            openweather_key=config.OPENWEATHER_API_KEY,
            google_maps_key=config.GOOGLE_MAPS_API_KEY
        )
    
    def search_flights(
        self, 
        origin: str, 
        destination: str, 
        departure: str, 
        return_date: Optional[str] = None,
        max_results: int = 10
    ) -> List[Dict]:
        """Search flights using Amadeus API.
        
        Args:
            origin: Origin airport code (e.g., 'SFO')
            destination: Destination airport code (e.g., 'MUC')
            departure: Departure date (YYYY-MM-DD)
            return_date: Return date (YYYY-MM-DD), optional for one-way
            max_results: Maximum number of results to return
            
        Returns:
            List of flight offers
        """
        try:
            params = {
                "originLocationCode": origin,
                "destinationLocationCode": destination,
                "departureDate": departure,
                "adults": 1,
                "max": max_results
            }
            
            if return_date:
                params["returnDate"] = return_date
                
            response = self.amadeus_client.shopping.flight_offers_search.get(**params)
            return response.data
        except Exception as e:
            print(f"Flight search error: {e}")
            return []
    
    def search_hotels(
        self, 
        city_id: str, 
        checkin: str, 
        checkout: str,
        adults: int = 1
    ) -> List[Dict]:
        """Search hotels using Booking.com API via RapidAPI.
        
        Args:
            city_id: Booking.com destination ID
            checkin: Check-in date (YYYY-MM-DD)
            checkout: Check-out date (YYYY-MM-DD)
            adults: Number of adults
            
        Returns:
            List of hotel offers
        """
        url = "https://booking-com15.p.rapidapi.com/api/v1/hotels/searchHotels"
        headers = {
            "X-RapidAPI-Key": self.rapidapi_key,
            "X-RapidAPI-Host": "booking-com15.p.rapidapi.com"
        }
        
        params = {
            "arrival_date": checkin,
            "departure_date": checkout,
            "dest_id": city_id,
            "search_type": "CITY",
            "adults": str(adults),
            "languagecode": "en-us",
            "currency_code": "USD"
        }
        
        try:
            response = requests.get(url, headers=headers, params=params, timeout=10)
            print(f"Hotel search response status: {response.status_code}")  # Debugging line
            response.raise_for_status()
            
            data = response.json()
            print(f"Hotel search response structure: {list(data.keys())}")  # Debug structure
            
            # Check different possible response structures
            if 'data' in data and 'hotels' in data['data']:
                hotels = data['data']['hotels']
                print(f"Found {len(hotels)} hotels in data.hotels")  # Debug count
                return hotels
            elif 'result' in data:
                return data['result']
            elif 'data' in data:
                return data['data'] if isinstance(data['data'], list) else []
            else:
                print(f"Unexpected response structure: {data}")
                return []
                
        except Exception as e:
            print(f"Hotel search error: {e}")
            return []
    
    def get_weather_forecast(self, city: str, days: int = 5) -> Dict:
        """Get weather forecast using OpenWeatherMap API.
        
        Args:
            city: City name
            days: Number of days to forecast (max 5 for free tier)
            
        Returns:
            Weather forecast data
        """
        url = "http://api.openweathermap.org/data/2.5/forecast"
        params = {
            'q': city,
            'appid': self.openweather_key,
            'units': 'imperial',
            'cnt': min(days * 8, 40)  # 8 forecasts per day, max 40 for free tier
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Weather forecast error: {e}")
            return {}
    
    def get_current_weather(self, city: str) -> Dict:
        """Get current weather conditions.
        
        Args:
            city: City name
            
        Returns:
            Current weather data
        """
        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {
            'q': city,
            'appid': self.openweather_key,
            'units': 'metric'
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Current weather error: {e}")
            return {}
    
    def get_distance_matrix(
        self, 
        origins: List[str], 
        destinations: List[str],
        mode: str = "driving"
    ) -> Dict:
        """Get distance and duration between locations using Google Maps.
        
        Args:
            origins: List of origin addresses
            destinations: List of destination addresses
            mode: Travel mode (driving, walking, transit, bicycling)
            
        Returns:
            Distance matrix data
        """
        url = "https://maps.googleapis.com/maps/api/distancematrix/json"
        params = {
            'origins': '|'.join(origins),
            'destinations': '|'.join(destinations),
            'mode': mode,
            'units': 'metric',
            'key': self.google_maps_key
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Distance matrix error: {e}")
            return {}
