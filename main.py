"""Main application entry point for the Business Travel Agent."""

import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.agents.travel_agent import BusinessTravelAgent
from src.utils.config import config


def main():
    """Main application function."""
    print("🌍 Business Travel Agent")
    print("=" * 50)
    
    # Check API keys
    if not config.validate_required_keys():
        print("❌ Missing required API keys!")
        missing_keys = config.get_missing_keys()
        print(f"Please add the following keys to your .env file: {', '.join(missing_keys)}")
        print("\nCopy .env.example to .env and add your API keys.")
        return
    
    print("✅ API keys validated successfully!")
    print("\nInitializing Business Travel Agent...")
    
    try:
        # Create the travel agent
        agent = BusinessTravelAgent(verbose=True)
        print("✅ Agent initialized successfully!")
        
        # Example usage
        print("\n" + "="*50)
        print("EXAMPLE TRIP PLANNING")
        print("="*50)
        
        sample_request = """
        Plan a business trip to Munich from San Francisco, 
        December 15-18, 2025, budget $3000, prefer morning flights
        """
        
        print(f"Request: {sample_request.strip()}")
        print("\nPlanning your trip...")
        print("-" * 50)
        
        # Plan the trip
        result = agent.plan_trip(sample_request)
        print(result)
        
        # Interactive mode
        print("\n" + "="*50)
        print("INTERACTIVE MODE")
        print("="*50)
        print("Enter your travel requests (type 'quit' to exit):")
        
        while True:
            try:
                user_input = input("\n🎯 Your request: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 Thank you for using Business Travel Agent!")
                    break
                
                if not user_input:
                    continue
                
                print("\nPlanning your trip...")
                print("-" * 50)
                
                result = agent.plan_trip(user_input)
                print(result)
                
            except KeyboardInterrupt:
                print("\n👋 Thank you for using Business Travel Agent!")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}")
                continue
        
    except Exception as e:
        print(f"❌ Failed to initialize agent: {str(e)}")
        print("Please check your API keys and try again.")


if __name__ == "__main__":
    main()
