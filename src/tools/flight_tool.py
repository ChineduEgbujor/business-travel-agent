"""Flight search tool for finding flights within budget."""

from langchain.tools import Tool
from ..services.travel_apis import TravelAPIs
from typing import Dict, Any
import json


def search_flights_api(input_str: str) -> str:
    """Search for flights within budget constraints.
    
    Args:
        input_str: Combined string with origin, destination, dates, and budget 
                  (e.g., 'SFO, MUC, December 15-18, 2025, $3000')
        
    Returns:
        Flight search results as formatted string
    """
    try:
        # Parse the input string
        parts = [part.strip() for part in input_str.split(',')]
        if len(parts) < 4:
            return "Please provide: origin, destination, dates, budget (e.g., 'SFO, MUC, December 15-18, 2025, $3000')"
        
        origin = parts[0]
        destination = parts[1] 
        dates = parts[2]
        budget = parts[4]
        apis = TravelAPIs.from_config()
        
        # Parse dates (simplified - in production, use proper date parsing)
        # For now, assume format like "March 15-18, 2025" or specific dates
        departure_date = "2025-08-15"  # This should be parsed from dates input
        return_date = "2025-08-18"     # This should be parsed from dates input
        
        # Parse budget (remove $ and convert to number)
        budget_amount = float(budget.replace('$', '').replace(',', ''))
        
        flights = apis.search_flights(origin, destination, departure_date, return_date)
        
        if not flights:
            return f"No flights found from {origin} to {destination} for {dates}"
        
        # Filter and format results
        suitable_flights = []
        suitable_flights.append(f"Flight options from {origin} to {destination}:")
        suitable_flights.append(f"Budget: {budget}")
        suitable_flights.append("")
        
        for i, flight in enumerate(flights[:5]):  # Show top 5 results
            try:
                # Extract flight details (Amadeus API structure)
                price = flight.get('price', {}).get('total', 'N/A')
                currency = flight.get('price', {}).get('currency', 'USD')
                
                # Check if within budget
                if price != 'N/A':
                    flight_price = float(price)
                    if flight_price <= budget_amount:
                        itineraries = flight.get('itineraries', [])
                        if itineraries:
                            segments = itineraries[0].get('segments', [])
                            if segments:
                                departure_time = segments[0].get('departure', {}).get('at', 'N/A')
                                arrival_time = segments[-1].get('arrival', {}).get('at', 'N/A')
                                duration = itineraries[0].get('duration', 'N/A')
                                
                                suitable_flights.append(f"Flight {i+1}:")
                                suitable_flights.append(f"  Price: {currency} {price}")
                                suitable_flights.append(f"  Departure: {departure_time}")
                                suitable_flights.append(f"  Arrival: {arrival_time}")
                                suitable_flights.append(f"  Duration: {duration}")
                                suitable_flights.append("")
            except Exception as e:
                continue
        
        if len(suitable_flights) <= 3:  # Only header and budget info
            suitable_flights.append("No flights found within budget range.")
        
        return "\n".join(suitable_flights)
        
    except Exception as e:
        return f"Error searching flights: {str(e)}"


# Create the flight tool
flight_tool = Tool(
    name="search_flights",
    func=search_flights_api,
    description="""Search for flights within budget constraints.
    Input should be origin, destination, dates, and budget separated by commas.
    Example: 'SFO, MUC, December 15-18, 2025, $3000'
    Returns flight options with prices, times, and duration within budget."""
)
