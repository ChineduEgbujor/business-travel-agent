"""Example usage of the Business Travel Agent."""

import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.agents.travel_agent import create_business_travel_agent


def example_trip_planning():
    """Demonstrate trip planning capabilities."""
    print("🌍 Business Travel Agent - Example Usage")
    print("=" * 50)
    
    try:
        # Create the agent
        agent = create_business_travel_agent(verbose=True)
        
        # Example requests
        requests = [
            "Plan a 3-day business trip to London from New York, budget $2500, departing next Monday",
            "I need a weekend trip to Berlin from San Francisco, prefer luxury hotels, budget $4000",
            "Quick business trip to Tokyo, 2 days, economy travel, budget $1800"
        ]
        
        for i, request in enumerate(requests, 1):
            print(f"\n{'='*20} EXAMPLE {i} {'='*20}")
            print(f"Request: {request}")
            print("\nResponse:")
            print("-" * 50)
            
            try:
                result = agent.plan_trip(request)
                print(result)
            except Exception as e:
                print(f"Error: {str(e)}")
            
            print("\n" + "="*60)
        
    except Exception as e:
        print(f"Error initializing agent: {str(e)}")
        print("Please ensure your API keys are configured in the .env file.")


if __name__ == "__main__":
    example_trip_planning()
