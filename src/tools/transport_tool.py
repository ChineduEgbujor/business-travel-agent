"""Ground transportation planning tool."""

from langchain.tools import Tool
from ..services.travel_apis import TravelAPIs
from typing import Dict, Any
import json


def plan_ground_transport(input_str: str) -> str:
    """Plan ground transportation between airport and hotel.
    
    Args:
        input_str: Combined string with airport, hotel, and city
                  (e.g., 'MUC, Hotel Vier Jahreszeiten, Munich')
        
    Returns:
        Transportation options and recommendations
    """
    try:
        # Parse the input string
        parts = [part.strip() for part in input_str.split(',')]
        if len(parts) < 3:
            return "Please provide: airport, hotel, city (e.g., 'MUC, Hotel Vier Jahreszeiten, Munich')"
        
        airport = parts[0]
        hotel = parts[1] 
        city = parts[2]
        apis = TravelAPIs.from_config()
        
        # Airport to city center mappings (simplified)
        airport_locations = {
            'SFO': 'San Francisco International Airport',
            'MUC': 'Munich Airport',
            'LAX': 'Los Angeles International Airport',
            'JFK': 'John F. Kennedy International Airport',
            'LHR': 'London Heathrow Airport'
        }
        
        airport_name = airport_locations.get(airport, f"{airport} Airport")
        
        # Get distance and duration using Google Maps API
        origins = [airport_name]
        destinations = [f"{hotel}, {city}"]
        
        # Get different transportation modes
        transport_options = []
        transport_options.append(f"Ground transportation from {airport} to {hotel} in {city}:")
        transport_options.append("")
        
        # Check driving option
        driving_data = apis.get_distance_matrix(origins, destinations, mode="driving")
        if driving_data and 'rows' in driving_data:
            elements = driving_data['rows'][0]['elements']
            if elements and elements[0]['status'] == 'OK':
                distance = elements[0]['distance']['text']
                duration = elements[0]['duration']['text']
                
                transport_options.append("🚗 TAXI/RIDE SHARE:")
                transport_options.append(f"  Distance: {distance}")
                transport_options.append(f"  Duration: {duration}")
                transport_options.append(f"  Estimated cost: $30-60 (depending on city)")
                transport_options.append("")
        
        # Check public transit option
        transit_data = apis.get_distance_matrix(origins, destinations, mode="transit")
        if transit_data and 'rows' in transit_data:
            elements = transit_data['rows'][0]['elements']
            if elements and elements[0]['status'] == 'OK':
                distance = elements[0]['distance']['text']
                duration = elements[0]['duration']['text']
                
                transport_options.append("🚌 PUBLIC TRANSIT:")
                transport_options.append(f"  Distance: {distance}")
                transport_options.append(f"  Duration: {duration}")
                transport_options.append(f"  Estimated cost: $5-15")
                transport_options.append("")
        
        # Add city-specific recommendations
        city_recommendations = {
            'Munich': [
                "🚆 S-BAHN (Recommended):",
                "  S1 or S8 lines connect airport to city center",
                "  Duration: ~40 minutes to Marienplatz",
                "  Cost: ~€12 with day ticket",
                "",
                "🚌 LUFTHANSA EXPRESS BUS:",
                "  Direct to city center",
                "  Duration: ~45 minutes",
                "  Cost: ~€11"
            ],
            'San Francisco': [
                "🚆 BART (Recommended):",
                "  Direct connection to downtown",
                "  Duration: ~30 minutes to downtown",
                "  Cost: ~$10",
                "",
                "🚌 AIRPORT SHUTTLE:",
                "  Door-to-door service",
                "  Duration: 45-60 minutes",
                "  Cost: ~$25"
            ]
        }
        
        if city in city_recommendations:
            transport_options.extend(city_recommendations[city])
            transport_options.append("")
        
        # General recommendations
        transport_options.append("💡 RECOMMENDATIONS:")
        transport_options.append("• For business travel: Taxi/ride-share for convenience")
        transport_options.append("• For budget travel: Public transit")
        transport_options.append("• Consider traffic time and luggage when choosing")
        transport_options.append("• Pre-book airport transfers for guaranteed service")
        
        return "\n".join(transport_options)
        
    except Exception as e:
        return f"Error planning ground transportation: {str(e)}"


# Create the transport tool
transport_tool = Tool(
    name="plan_transport",
    func=plan_ground_transport,
    description="""Plan ground transportation between airport and hotel.
    Input should be airport code, hotel name, and city separated by commas.
    Example: 'MUC, Hotel Vier Jahreszeiten, Munich'
    Returns transportation options with costs, duration, and recommendations."""
)
