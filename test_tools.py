"""Test individual tool functions directly."""

import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))


def test_weather_tool():
    """Test the weather tool function directly."""
    print("🌤️ Testing Weather Tool Function")
    print("-" * 30)
    
    try:
        from src.tools.weather_tool import get_weather_forecast
        
        # Test with the format the agent will use
        test_input = "Munich, December 15-18, 2025"
        print(f"Input: {test_input}")
        
        result = get_weather_forecast(test_input)
        print(f"Output:\n{result}")
        
        return "Error" not in result
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_flight_tool():
    """Test the flight tool function directly."""
    print("\n✈️ Testing Flight Tool Function")
    print("-" * 30)
    
    try:
        from src.tools.flight_tool import search_flights_api
        
        # Test with the format the agent will use
        test_input = "SFO, MUC, December 15-18, 2025, $3000"
        print(f"Input: {test_input}")
        
        result = search_flights_api(test_input)
        print(f"Output:\n{result}")
        
        return "Error" not in result
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_hotel_tool():
    """Test the hotel tool function directly."""
    print("\n🏨 Testing Hotel Tool Function")
    print("-" * 30)
    
    try:
        from src.tools.hotel_tool import search_hotels_api
        
        # Test with the format the agent will use
        test_input = "Munich, December 15-18, 2025, $1000, cold and snowy"
        print(f"Input: {test_input}")
        
        result = search_hotels_api(test_input)
        print(f"Output:\n{result}")
        
        return "Error" not in result
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_transport_tool():
    """Test the transport tool function directly."""
    print("\n🚗 Testing Transport Tool Function")
    print("-" * 30)
    
    try:
        from src.tools.transport_tool import plan_ground_transport
        
        # Test with the format the agent will use
        test_input = "MUC, Hotel Vier Jahreszeiten, Munich"
        print(f"Input: {test_input}")
        
        result = plan_ground_transport(test_input)
        print(f"Output:\n{result}")
        
        return "Error" not in result
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_optimization_tool():
    """Test the optimization tool function directly."""
    print("\n🎯 Testing Optimization Tool Function")
    print("-" * 30)
    
    try:
        from src.tools.optimization_tool import optimize_travel_plan
        
        # Test with the format the agent will use
        test_input = "Flight SFO-MUC $800; Hotel Marriott $200/night; Taxi to hotel $50; $3000"
        print(f"Input: {test_input}")
        
        result = optimize_travel_plan(test_input)
        print(f"Output:\n{result}")
        
        return "Error" not in result
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_config():
    """Test configuration loading."""
    print("\n⚙️ Testing Configuration")
    print("-" * 25)
    
    try:
        from src.utils.config import config
        
        print("Checking API key configuration...")
        missing = config.get_missing_keys()
        
        if missing:
            print(f"⚠️ Missing keys: {', '.join(missing)}")
            print("Some tools may not work without proper API keys")
        else:
            print("✅ All API keys configured")
            
        # Test each key without revealing the actual values
        keys_to_check = [
            "OPENWEATHER_API_KEY",
            "AMADEUS_CLIENT_ID", 
            "AMADEUS_CLIENT_SECRET",
            "RAPIDAPI_KEY",
            "GOOGLE_MAPS_API_KEY",
            "GOOGLE_API_KEY"
        ]
        
        for key in keys_to_check:
            value = getattr(config, key, None)
            status = "✅ Set" if value else "❌ Missing"
            print(f"  {key}: {status}")
            
        return True
        
    except Exception as e:
        print(f"❌ Config error: {e}")
        return False


if __name__ == "__main__":
    print("🔧 TOOL FUNCTION TESTS")
    print("=" * 40)
    print("Testing each tool function individually...")
    print("This tests the parsing and basic functionality")
    print("without requiring valid API responses.")
    print()
    
    # Test configuration first
    config_ok = test_config()
    
    # Test each tool function
    tests = [
        ("Weather Tool", test_weather_tool),
        ("Flight Tool", test_flight_tool),
        ("Hotel Tool", test_hotel_tool),
        ("Transport Tool", test_transport_tool),
        ("Optimization Tool", test_optimization_tool)
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ {name} test failed with exception: {e}")
            results.append((name, False))
    
    # Summary
    print("\n📊 TOOL TEST SUMMARY")
    print("=" * 30)
    passed = 0
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{name}: {status}")
        if result:
            passed += 1
    
    print(f"\nPassed: {passed}/{len(results)} tool tests")
    
    if not config_ok:
        print("\n⚠️ Configuration issues detected.")
        print("Check your .env file and API keys.")
    elif passed == len(results):
        print("\n🎉 All tool functions are working!")
        print("Run 'python quick_test.py' to test actual API connections.")
    else:
        print(f"\n⚠️ {len(results) - passed} tool test(s) failed.")
        print("Check the error messages above.")
