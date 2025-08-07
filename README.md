# Business Travel Agent

An intelligent business travel planning assistant built with LangChain that helps optimize travel itineraries based on budget, weather conditions, and preferences.

## Features

- ✈️ Flight search with budget optimization
- 🏨 Hotel recommendations based on weather conditions
- 🌤️ Weather forecast integration
- 🚗 Ground transportation planning
- 🤖 AI-powered itinerary optimization
- 💬 Conversational interface with memory

## Project Structure

```
business-travel-agent/
├── src/
│   ├── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   └── travel_agent.py
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── weather_tool.py
│   │   ├── flight_tool.py
│   │   ├── hotel_tool.py
│   │   ├── transport_tool.py
│   │   └── optimization_tool.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── api_client.py
│   │   └── travel_apis.py
│   └── utils/
│       ├── __init__.py
│       └── config.py
├── tests/
│   ├── __init__.py
│   ├── test_agents/
│   ├── test_tools/
│   └── test_services/
├── requirements.txt
├── .env.example
├── .gitignore
├── main.py
└── README.md
```

## Setup

1. Clone the repository
2. Create a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and add your API keys:

   ```bash
   cp .env.example .env
   ```

5. Run the application:
   ```bash
   python main.py
   ```

## API Keys Required

- OpenAI API Key
- Amadeus API (Client ID & Secret)
- RapidAPI Key (for Booking.com)
- OpenWeatherMap API Key
- Google Maps API Key

## Usage

```python
from src.agents.travel_agent import BusinessTravelAgent

agent = BusinessTravelAgent()
result = agent.plan_trip(
    "Plan a business trip to Munich from San Francisco, "
    "March 15-18, budget $3000, prefer morning flights"
)
print(result)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License
