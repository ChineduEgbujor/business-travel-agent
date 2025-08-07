"""Weather tool for getting weather forecasts."""

from langchain.tools import Tool
from ..services.travel_apis import TravelAPIs
from typing import Dict, Any
import json


def get_weather_forecast(input_str: str) -> str:
    """Get weather forecast for a travel destination.
    
    Args:
        input_str: Combined string with destination and dates (e.g., "Munich, December 15-18, 2025")
        
    Returns:
        Weather forecast information as formatted string
    """
    try:
        # Parse the input string to extract destination
        # For now, take everything before the first comma as the destination
        parts = input_str.split(',')
        destination = parts[0].strip()
        dates = parts[1].strip() if len(parts) > 1 else "upcoming days"
        
        apis = TravelAPIs.from_config()
        weather_data = apis.get_weather_forecast(destination)
        
        if not weather_data or 'list' not in weather_data:
            return f"Could not retrieve weather data for {destination}"
        
        # Format weather information
        forecast_info = []
        forecast_info.append(f"Weather forecast for {destination} ({dates}):")
        
        # Get current weather if available
        current = apis.get_current_weather(destination)
        if current and 'main' in current:
            temp = current['main']['temp']
            desc = current['weather'][0]['description']
            forecast_info.append(f"Current: {temp}°C, {desc}")
        
        # Process forecast data (first 5 entries for next few days)
        for i, forecast in enumerate(weather_data['list'][:5]):
            date_time = forecast['dt_txt']
            temp = forecast['main']['temp']
            desc = forecast['weather'][0]['description']
            humidity = forecast['main']['humidity']
            
            forecast_info.append(f"{date_time}: {temp}°C, {desc}, Humidity: {humidity}%")
        
        return "\n".join(forecast_info)
        
    except Exception as e:
        return f"Error retrieving weather forecast: {str(e)}"


# Create the weather tool
weather_tool = Tool(
    name="check_weather",
    func=get_weather_forecast,
    description="""Get weather forecast for travel destination and dates. 
    Input should be destination city and dates combined in one string (e.g., 'Munich, December 15-18, 2025').
    Returns detailed weather forecast including temperature, conditions, and humidity."""
)
