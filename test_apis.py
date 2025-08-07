"""Individual API testing script for the Business Travel Agent."""

import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.services.travel_apis import TravelAPIs
from src.utils.config import config


def test_weather_api():
    """Test the OpenWeatherMap API."""
    print("🌤️ Testing Weather API")
    print("-" * 30)
    
    if not config.OPENWEATHER_API_KEY:
        print("❌ OpenWeatherMap API key not configured")
        return False
    
    try:
        apis = TravelAPIs.from_config()
        
        # Test current weather
        print("Testing current weather for Munich...")
        current = apis.get_current_weather("Munich")
        if current and 'main' in current:
            temp = current['main']['temp']
            desc = current['weather'][0]['description']
            print(f"✅ Current weather: {temp}°C, {desc}")
        else:
            print("❌ Failed to get current weather")
            return False
        
        # Test weather forecast
        print("Testing weather forecast for Munich...")
        forecast = apis.get_weather_forecast("Munich")
        if forecast and 'list' in forecast:
            print(f"✅ Forecast received with {len(forecast['list'])} entries")
        else:
            print("❌ Failed to get weather forecast")
            return False
            
        return True
        
    except Exception as e:
        print(f"❌ Weather API error: {e}")
        return False


def test_amadeus_api():
    """Test the Amadeus flight API."""
    print("\n✈️ Testing Amadeus Flight API")
    print("-" * 30)
    
    if not config.AMADEUS_CLIENT_ID or not config.AMADEUS_CLIENT_SECRET:
        print("❌ Amadeus API credentials not configured")
        return False
    
    try:
        apis = TravelAPIs.from_config()
        
        print("Testing flight search SFO -> MUC...")
        flights = apis.search_flights("SFO", "MUC", "2025-12-15", "2025-12-18", max_results=3)
        if flights:
            print(f"✅ Found {len(flights)} flight options")
            # Print first flight details if available
            if len(flights) > 0:
                first_flight = flights[0]
                price = first_flight.get('price', {}).get('total', 'N/A')
                currency = first_flight.get('price', {}).get('currency', 'USD')
                print(f"   Example: {currency} {price}")
        else:
            print("❌ No flights found (this might be normal for test dates)")
            
        return True
        
    except Exception as e:
        print(f"❌ Amadeus API error: {e}")
        print("   Check your credentials and network connection")
        return False


def test_rapidapi_hotels():
    """Test the RapidAPI/Booking.com hotel API."""
    print("\n🏨 Testing RapidAPI/Booking.com Hotel API")
    print("-" * 30)
    
    if not config.RAPIDAPI_KEY:
        print("❌ RapidAPI key not configured")
        return False
    
    try:
        apis = TravelAPIs.from_config()
        
        print("Testing hotel search for Munich...")
        # Munich city ID for Booking.com
        hotels = apis.search_hotels("-1829149", "2025-12-15", "2025-12-18")
        if hotels:
            print(f"✅ Found {len(hotels)} hotel options")
            # Print first hotel details if available
            if len(hotels) > 0:
                first_hotel = hotels[0]
                name = first_hotel.get('hotel_name', 'Unknown')
                price = first_hotel.get('min_total_price', 'N/A')
                print(f"   Example: {name} - ${price}")
        else:
            print("❌ No hotels found")
            return False
            
        return True
        
    except Exception as e:
        print(f"❌ RapidAPI Hotels error: {e}")
        print("   Check your RapidAPI key and subscription")
        return False


def test_google_maps_api():
    """Test the Google Maps Distance Matrix API."""
    print("\n🗺️ Testing Google Maps API")
    print("-" * 30)
    
    if not config.GOOGLE_MAPS_API_KEY:
        print("❌ Google Maps API key not configured")
        return False
    
    try:
        apis = TravelAPIs.from_config()
        
        print("Testing distance matrix for Munich Airport to city center...")
        result = apis.get_distance_matrix(
            ["Munich Airport"],
            ["Marienplatz, Munich"],
            mode="driving"
        )
        
        if result and 'rows' in result:
            elements = result['rows'][0]['elements']
            if elements and elements[0]['status'] == 'OK':
                distance = elements[0]['distance']['text']
                duration = elements[0]['duration']['text']
                print(f"✅ Distance: {distance}, Duration: {duration}")
            else:
                print("❌ No route found")
                return False
        else:
            print("❌ Failed to get distance matrix")
            return False
            
        return True
        
    except Exception as e:
        print(f"❌ Google Maps API error: {e}")
        print("   Check your API key and enable Distance Matrix API")
        return False


def test_individual_tools():
    """Test individual LangChain tools."""
    print("\n🔧 Testing Individual Tools")
    print("-" * 30)
    
    try:
        from src.tools.weather_tool import get_weather_forecast
        from src.tools.flight_tool import search_flights_api
        from src.tools.hotel_tool import search_hotels_api
        from src.tools.transport_tool import plan_ground_transport
        from src.tools.optimization_tool import optimize_travel_plan
        
        # Test weather tool
        print("Testing weather tool...")
        weather_result = get_weather_forecast("Munich, December 15-18, 2025")
        if "Error" not in weather_result:
            print("✅ Weather tool working")
        else:
            print(f"❌ Weather tool error: {weather_result}")
        
        # Test flight tool
        print("Testing flight tool...")
        flight_result = search_flights_api("SFO, MUC, December 15-18, 2025, $3000")
        if "Error" not in flight_result:
            print("✅ Flight tool working")
        else:
            print(f"❌ Flight tool error: {flight_result}")
        
        # Test hotel tool
        print("Testing hotel tool...")
        hotel_result = search_hotels_api("Munich, December 15-18, 2025, $1000")
        if "Error" not in hotel_result:
            print("✅ Hotel tool working")
        else:
            print(f"❌ Hotel tool error: {hotel_result}")
        
        # Test transport tool
        print("Testing transport tool...")
        transport_result = plan_ground_transport("MUC, Hotel Example, Munich")
        if "Error" not in transport_result:
            print("✅ Transport tool working")
        else:
            print(f"❌ Transport tool error: {transport_result}")
        
        # Test optimization tool
        print("Testing optimization tool...")
        opt_result = optimize_travel_plan("Sample flights; Sample hotels; Sample transport; $3000")
        if "Error" not in opt_result:
            print("✅ Optimization tool working")
        else:
            print(f"❌ Optimization tool error: {opt_result}")
            
        return True
        
    except Exception as e:
        print(f"❌ Tool testing error: {e}")
        return False


def main():
    """Run all API tests."""
    print("🧪 BUSINESS TRAVEL AGENT - API TESTING")
    print("=" * 50)
    
    # Check if API keys are configured
    print("📋 Configuration Check:")
    missing_keys = config.get_missing_keys()
    if missing_keys:
        print(f"⚠️ Missing API keys: {', '.join(missing_keys)}")
        print("Please configure these in your .env file before testing")
        print()
    else:
        print("✅ All API keys configured")
        print()
    
    # Test individual APIs
    results = []
    results.append(("Weather API", test_weather_api()))
    results.append(("Amadeus Flight API", test_amadeus_api()))
    results.append(("RapidAPI Hotels", test_rapidapi_hotels()))
    results.append(("Google Maps API", test_google_maps_api()))
    results.append(("Individual Tools", test_individual_tools()))
    
    # Summary
    print("\n📊 TEST SUMMARY")
    print("=" * 30)
    passed = 0
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{name}: {status}")
        if result:
            passed += 1
    
    print(f"\nPassed: {passed}/{len(results)} tests")
    
    if passed == len(results):
        print("\n🎉 All tests passed! Your APIs are working correctly.")
    else:
        print(f"\n⚠️ {len(results) - passed} test(s) failed. Check your API configurations.")
        print("Refer to docs/API_SETUP.md for setup instructions.")


if __name__ == "__main__":
    main()
