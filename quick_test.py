"""Quick API test for specific services."""

import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.services.travel_apis import TravelAPIs
from src.utils.config import config


def quick_weather_test():
    """Quick test just for weather API."""
    print("🌤️ Quick Weather API Test")
    print("-" * 25)
    
    if not config.OPENWEATHER_API_KEY:
        print("❌ OpenWeatherMap API key not set")
        print("Set OPENWEATHER_API_KEY in your .env file")
        return
    
    try:
        apis = TravelAPIs.from_config()
        
        # Test with a simple city
        print("Testing weather for London...")
        current = apis.get_current_weather("London")
        
        if current and 'main' in current:
            temp = current['main']['temp']
            desc = current['weather'][0]['description']
            feels_like = current['main']['feels_like']
            print(f"✅ Temperature: {temp}°C (feels like {feels_like}°C)")
            print(f"   Conditions: {desc}")
            print(f"   API is working correctly!")
        else:
            print("❌ No weather data received")
            print(f"   Response: {current}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("   Check your API key and internet connection")


def quick_amadeus_test():
    """Quick test just for Amadeus API."""
    print("\n✈️ Quick Amadeus API Test")
    print("-" * 25)
    
    if not config.AMADEUS_CLIENT_ID or not config.AMADEUS_CLIENT_SECRET:
        print("❌ Amadeus credentials not set")
        print("Set AMADEUS_CLIENT_ID and AMADEUS_CLIENT_SECRET in your .env file")
        return
    
    try:
        apis = TravelAPIs.from_config()
        
        # Simple availability check (doesn't require specific dates)
        print("Testing Amadeus connection...")
        
        # Try to search for flights (may return empty for future dates)
        flights = apis.search_flights("LAX", "JFK", "2025-12-15", "2025-12-18", max_results=1)
        
        print(f"✅ Amadeus API connection successful")
        print(f"   Found {len(flights) if flights else 0} flights")
        print(f"   API credentials are valid!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        if "Unauthorized" in str(e):
            print("   Check your Amadeus API credentials")
        elif "token" in str(e).lower():
            print("   API token issue - credentials may be invalid")
        else:
            print("   Check your internet connection and API limits")


def quick_rapidapi_test():
    """Quick test for RapidAPI Hotels."""
    print("\n🏨 Quick RapidAPI Test")
    print("-" * 20)
    
    if not config.RAPIDAPI_KEY:
        print("❌ RapidAPI key not set")
        print("Set RAPIDAPI_KEY in your .env file")
        return
    
    try:
        import requests
        
        # Test RapidAPI connection with a simple endpoint
        headers = {
            'X-RapidAPI-Key': config.RAPIDAPI_KEY,
            'X-RapidAPI-Host': 'booking-com15.p.rapidapi.com'
        }
        
        # Simple test endpoint
        url = "https://booking-com15.p.rapidapi.com/api/v1/hotels/searchDestination"
        params = {'query': 'London'}
        
        print("Testing RapidAPI connection...")
        response = requests.get(url, headers=headers, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ RapidAPI connection successful")
            print(f"   Status: {response.status_code}")
            print(f"   API key is valid!")
        else:
            print(f"❌ API returned status {response.status_code}")
            print(f"   Response: {response.text[:100]}...")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("   Check your RapidAPI key and subscription")


def quick_google_maps_test():
    """Quick test for Google Maps API."""
    print("\n🗺️ Quick Google Maps Test")
    print("-" * 23)
    
    if not config.GOOGLE_MAPS_API_KEY:
        print("❌ Google Maps API key not set")
        print("Set GOOGLE_MAPS_API_KEY in your .env file")
        return
    
    try:
        import requests
        
        # Simple geocoding test
        url = "https://maps.googleapis.com/maps/api/geocode/json"
        params = {
            'address': 'London',
            'key': config.GOOGLE_MAPS_API_KEY
        }
        
        print("Testing Google Maps API...")
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data['status'] == 'OK':
                location = data['results'][0]['geometry']['location']
                print(f"✅ Google Maps API working")
                print(f"   London coordinates: {location['lat']}, {location['lng']}")
                print(f"   API key is valid!")
            else:
                print(f"❌ API error: {data['status']}")
                if data['status'] == 'REQUEST_DENIED':
                    print("   Check if your API key has the right permissions")
        else:
            print(f"❌ HTTP error {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("   Check your API key and enable required services")


if __name__ == "__main__":
    print("🚀 QUICK API TESTS")
    print("=" * 30)
    print("Testing each API individually...")
    
    quick_weather_test()
    quick_amadeus_test()
    quick_rapidapi_test()
    quick_google_maps_test()
    
    print("\n" + "=" * 30)
    print("Quick tests complete!")
    print("For detailed testing, run: python test_apis.py")
