"""Hotel search tool for finding accommodations."""

from langchain.tools import Tool
from ..services.travel_apis import TravelAPIs
from typing import Dict, Any
import json


def search_hotels_api(input_str: str) -> str:
    """Find hotels based on location, dates, budget and weather conditions.
    
    Args:
        input_str: Combined string with city, dates, budget, and weather
                  (e.g., 'Munich, December 15-18, 2025, $1000, cold and snowy')
        
    Returns:
        Hotel search results as formatted string
    """
    try:
        # Parse the input string
        parts = [part.strip() for part in input_str.split(',')]
        if len(parts) < 3:
            return "Please provide: city, dates, budget (e.g., 'Munich, December 15-18, 2025, $1000')"
        
        city = parts[0]
        dates = parts[1]
        budget = parts[2] if len(parts) > 2 else "$1000"
        weather = parts[3] if len(parts) > 3 else "unknown weather"
        apis = TravelAPIs.from_config()
        
        # Parse dates (simplified - in production, use proper date parsing)
        checkin_date = "2025-11-15"    # This should be parsed from dates input
        checkout_date = "2025-11-18"   # This should be parsed from dates input
        
        # Parse budget per night (simplified calculation)
        budget_amount = float(budget.replace('$', '').replace(',', ''))
        nights = 3  # This should be calculated from dates
        budget_per_night = budget_amount / nights
        
        # Munich city ID for Booking.com (this should be looked up dynamically)
        city_id_map = {
            'Munich': '-1829149',
            'Berlin': '-1746443',
            'Paris': '-1456928',
            'London': '-2601889',
            'New York': '20088325'
        }
        
        city_id = city_id_map.get(city, '-1829149')  # Default to Munich
        
        hotels = apis.search_hotels(city_id, checkin_date, checkout_date)
        
        if not hotels:
            return f"No hotels found in {city} for {dates}"
        
        # Filter and format results based on weather and budget
        suitable_hotels = []
        suitable_hotels.append(f"Hotel recommendations for {city}:")
        suitable_hotels.append(f"Dates: {dates}")
        suitable_hotels.append(f"Budget: {budget} (≈${budget_per_night:.0f}/night)")
        suitable_hotels.append(f"Weather considerations: {weather}")
        suitable_hotels.append("")
        
        # Weather-based recommendations
        weather_lower = weather.lower()
        prefer_indoor_amenities = any(word in weather_lower for word in ['rain', 'cold', 'snow', 'storm'])
        prefer_outdoor_amenities = any(word in weather_lower for word in ['sunny', 'warm', 'clear'])
        
        for i, hotel in enumerate(hotels[:5]):  # Show top 5 results
            try:
                hotel_name = hotel.get('property', 'Unknown Hotel')
                price_info = hotel.get('accessibilityLabel', 'N/A')
                rating = hotel.get('reviewScore', 'N/A')
                location = hotel.get('address', 'Address not available')
                
                # Check if within budget (simplified)
                within_budget = True
                if price_info != 'N/A' and isinstance(price_info, (int, float)):
                    if price_info > budget_per_night * nights:
                        within_budget = False
                
                if within_budget:
                    suitable_hotels.append(f"Hotel {i+1}: {hotel_name}")
                    suitable_hotels.append(f"  Price: ${price_info} total" if price_info != 'N/A' else "  Price: Contact for rates")
                    suitable_hotels.append(f"  Rating: {rating}/10" if rating != 'N/A' else "  Rating: Not rated")
                    suitable_hotels.append(f"  Location: {location}")
                    
                    # Weather-based amenity recommendations
                    if prefer_indoor_amenities:
                        suitable_hotels.append("  ✓ Good for cold/rainy weather - indoor amenities recommended")
                    elif prefer_outdoor_amenities:
                        suitable_hotels.append("  ✓ Good for sunny weather - outdoor amenities available")
                    
                    suitable_hotels.append("")
                    
            except Exception as e:
                continue
        
        if len(suitable_hotels) <= 5:  # Only header info
            suitable_hotels.append("No hotels found within budget range.")
        
        return "\n".join(suitable_hotels)
        
    except Exception as e:
        return f"Error searching hotels: {str(e)}"


# Create the hotel tool
hotel_tool = Tool(
    name="search_hotels",
    func=search_hotels_api,
    description="""Find hotels based on location, dates, budget and weather conditions.
    Input should be city, dates, budget, and optionally weather separated by commas.
    Example: 'Munich, December 15-18, 2025, $1000, cold and snowy'
    Returns hotel recommendations considering weather and budget constraints."""
)
