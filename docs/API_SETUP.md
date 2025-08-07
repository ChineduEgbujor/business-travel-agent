# API Setup Guide

This guide will help you obtain the necessary API keys for the Business Travel Agent.

## Required APIs

### 1. OpenAI API Key

**Purpose**: Powers the AI agent for natural language processing and decision making

**Setup Steps**:

1. Visit [OpenAI API](https://platform.openai.com/api-keys)
2. Sign up or log in to your account
3. Create a new API key
4. Copy the key and add it to your `.env` file as `OPENAI_API_KEY`

**Cost**: Pay-per-use, typically $0.002 per 1K tokens for GPT-3.5-turbo

### 2. Amadeus API (Flight Search)

**Purpose**: Search for flights and get pricing information

**Setup Steps**:

1. Visit [Amadeus for Developers](https://developers.amadeus.com/)
2. Create a free account
3. Create a new application
4. Get your Client ID and Client Secret
5. Add them to your `.env` file as `AMADEUS_CLIENT_ID` and `AMADEUS_CLIENT_SECRET`

**Cost**: Free tier includes 1,000 API calls per month

### 3. RapidAPI Key (Hotel Search)

**Purpose**: Search for hotels via Booking.com API

**Setup Steps**:

1. Visit [RapidAPI](https://rapidapi.com/)
2. Sign up for a free account
3. Subscribe to the [Booking.com API](https://rapidapi.com/apidojo/api/booking/)
4. Get your RapidAPI key from the dashboard
5. Add it to your `.env` file as `RAPIDAPI_KEY`

**Cost**: Free tier available, paid plans for higher usage

### 4. OpenWeatherMap API

**Purpose**: Get weather forecasts for travel destinations

**Setup Steps**:

1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Create a free account
3. Generate an API key
4. Add it to your `.env` file as `OPENWEATHER_API_KEY`

**Cost**: Free tier includes 1,000 calls per day

### 5. Google Maps API (Optional)

**Purpose**: Calculate distances and travel times for ground transportation

**Setup Steps**:

1. Visit [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable the Distance Matrix API
4. Create credentials (API Key)
5. Add it to your `.env` file as `GOOGLE_MAPS_API_KEY`

**Cost**: Free tier includes $200 credit per month

## Environment File Setup

Create a `.env` file in your project root with the following format:

```env
# OpenAI
OPENAI_API_KEY=sk-your-openai-key-here

# Amadeus API
AMADEUS_CLIENT_ID=your-amadeus-client-id
AMADEUS_CLIENT_SECRET=your-amadeus-client-secret

# RapidAPI
RAPIDAPI_KEY=your-rapidapi-key-here

# OpenWeatherMap
OPENWEATHER_API_KEY=your-openweather-key-here

# Google Maps (Optional)
GOOGLE_MAPS_API_KEY=your-google-maps-key-here
```

## Testing Your Setup

Run the following command to test your API configuration:

```bash
python -c "from src.utils.config import config; print('✅ All keys configured!' if config.validate_required_keys() else '❌ Missing keys:', config.get_missing_keys())"
```

## Security Notes

- Never commit your `.env` file to version control
- Keep your API keys secure and don't share them
- Regularly rotate your API keys
- Monitor your API usage to avoid unexpected charges
- Use environment variables in production deployments
