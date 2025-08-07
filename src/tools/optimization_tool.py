"""Itinerary optimization tool for complete travel planning."""

from langchain.tools import Tool
from typing import Dict, Any
import json
import re


def optimize_travel_plan(input_str: str) -> str:
    """Optimize travel itinerary for cost and convenience.
    
    Args:
        input_str: Combined input with flight results, hotel results, transport results, and budget
                  separated by semicolons (e.g., 'flights info; hotels info; transport info; $3000')
        
    Returns:
        Optimized travel itinerary with recommendations
    """
    try:
        # Parse the input string - use semicolons to separate major sections
        parts = [part.strip() for part in input_str.split(';')]
        if len(parts) < 4:
            # If not enough parts, treat the whole input as a summary request
            budget = "$3000"  # Default budget
            flights = parts[0] if len(parts) > 0 else "No flight information provided"
            hotels = parts[1] if len(parts) > 1 else "No hotel information provided" 
            transport = parts[2] if len(parts) > 2 else "No transport information provided"
            if len(parts) > 3:
                budget = parts[3]
        else:
            flights = parts[0]
            hotels = parts[1]
            transport = parts[2]
            budget = parts[3]
        # Parse budget
        budget_amount = float(budget.replace('$', '').replace(',', ''))
        
        optimization_results = []
        optimization_results.append("🎯 OPTIMIZED TRAVEL ITINERARY")
        optimization_results.append("=" * 50)
        optimization_results.append("")
        
        # Extract and analyze costs from each component
        flight_costs = extract_costs_from_text(flights)
        hotel_costs = extract_costs_from_text(hotels)
        transport_costs = extract_costs_from_text(transport)
        
        # Calculate total estimated costs
        min_flight_cost = min(flight_costs) if flight_costs else 0
        min_hotel_cost = min(hotel_costs) if hotel_costs else 0
        min_transport_cost = min(transport_costs) if transport_costs else 30  # Default estimate
        
        total_min_cost = min_flight_cost + min_hotel_cost + min_transport_cost
        
        optimization_results.append(f"💰 BUDGET ANALYSIS:")
        optimization_results.append(f"Total Budget: ${budget_amount:,.2f}")
        optimization_results.append(f"Estimated Min Cost: ${total_min_cost:,.2f}")
        optimization_results.append(f"Remaining Budget: ${budget_amount - total_min_cost:,.2f}")
        optimization_results.append("")
        
        # Provide optimization recommendations
        if total_min_cost <= budget_amount * 0.8:  # Within 80% of budget
            optimization_results.append("✅ BUDGET STATUS: Excellent - Room for upgrades")
            optimization_results.append("")
            optimization_results.append("🎉 UPGRADE RECOMMENDATIONS:")
            optimization_results.append("• Consider business class flights")
            optimization_results.append("• Upgrade to higher-rated hotels")
            optimization_results.append("• Choose convenience over cost for transport")
            
        elif total_min_cost <= budget_amount:  # Within budget
            optimization_results.append("✅ BUDGET STATUS: Good - Within budget limits")
            optimization_results.append("")
            optimization_results.append("⚖️ BALANCED RECOMMENDATIONS:")
            optimization_results.append("• Stick with economy flights")
            optimization_results.append("• Choose mid-range hotels with good ratings")
            optimization_results.append("• Mix of taxi and public transport")
            
        else:  # Over budget
            optimization_results.append("⚠️ BUDGET STATUS: Over budget - Need adjustments")
            optimization_results.append("")
            optimization_results.append("💡 COST-SAVING RECOMMENDATIONS:")
            optimization_results.append("• Look for connecting flights instead of direct")
            optimization_results.append("• Consider hotels further from city center")
            optimization_results.append("• Use public transportation primarily")
            optimization_results.append("• Consider extending or shortening trip duration")
        
        optimization_results.append("")
        optimization_results.append("📋 OPTIMIZED ITINERARY SUMMARY:")
        optimization_results.append("")
        
        # Extract best options from each category
        best_flight = extract_best_option(flights, "flight")
        best_hotel = extract_best_option(hotels, "hotel")
        best_transport = extract_best_option(transport, "transport")
        
        optimization_results.append("✈️ RECOMMENDED FLIGHT:")
        optimization_results.append(f"   {best_flight}")
        optimization_results.append("")
        
        optimization_results.append("🏨 RECOMMENDED HOTEL:")
        optimization_results.append(f"   {best_hotel}")
        optimization_results.append("")
        
        optimization_results.append("🚗 RECOMMENDED TRANSPORT:")
        optimization_results.append(f"   {best_transport}")
        optimization_results.append("")
        
        # Additional business travel tips
        optimization_results.append("💼 BUSINESS TRAVEL TIPS:")
        optimization_results.append("• Book flights with flexible change policies")
        optimization_results.append("• Choose hotels with business centers and WiFi")
        optimization_results.append("• Consider proximity to meeting locations")
        optimization_results.append("• Account for jet lag in schedule planning")
        optimization_results.append("• Keep receipts for expense reporting")
        
        return "\n".join(optimization_results)
        
    except Exception as e:
        return f"Error optimizing travel plan: {str(e)}"


def extract_costs_from_text(text: str) -> list:
    """Extract cost values from text using regex."""
    # Look for patterns like $1,234.56 or USD 1234
    cost_patterns = [
        r'\$[\d,]+\.?\d*',  # $1,234.56
        r'USD\s*[\d,]+\.?\d*',  # USD 1234
        r'€[\d,]+\.?\d*',  # €1,234.56
        r'EUR\s*[\d,]+\.?\d*'  # EUR 1234
    ]
    
    costs = []
    for pattern in cost_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            # Extract numeric value
            numeric_value = re.sub(r'[^\d.]', '', match)
            if numeric_value:
                try:
                    costs.append(float(numeric_value))
                except ValueError:
                    continue
    
    return costs


def extract_best_option(text: str, category: str) -> str:
    """Extract the best option from search results."""
    lines = text.split('\n')
    
    if category == "flight":
        # Look for first flight option with price
        for i, line in enumerate(lines):
            if 'Flight 1:' in line and i + 1 < len(lines):
                return f"First available option with competitive pricing"
        return "Economy flight with flexible booking"
    
    elif category == "hotel":
        # Look for first hotel option
        for i, line in enumerate(lines):
            if 'Hotel 1:' in line and i + 1 < len(lines):
                return f"Highly-rated hotel with good location"
        return "Mid-range hotel with business amenities"
    
    elif category == "transport":
        # Recommend based on business travel needs
        if "TAXI/RIDE SHARE" in text:
            return "Taxi/ride-share for convenience and reliability"
        elif "PUBLIC TRANSIT" in text:
            return "Public transit for cost efficiency"
        else:
            return "Airport shuttle or pre-arranged transfer"
    
    return f"Best available {category} option within budget"


# Create the optimization tool
optimization_tool = Tool(
    name="optimize_itinerary",
    func=optimize_travel_plan,
    description="""Optimize travel itinerary for cost and convenience.
    Input should be flight results, hotel results, transport results, and budget separated by semicolons.
    Example: 'Flight options found; Hotel recommendations available; Transport planned; $3000'
    Returns optimized recommendations with budget analysis and best options for each category."""
)
