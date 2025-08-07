"""Configuration utilities for the Business Travel Agent."""

import os
from dotenv import load_dotenv
from typing import Optional

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for API keys and settings."""
    
    # OpenAI
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    # Google Gemini
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")

    # Google Gemini model
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
    
    # Amadeus
    AMADEUS_CLIENT_ID: str = os.getenv("AMADEUS_CLIENT_ID", "")
    AMADEUS_CLIENT_SECRET: str = os.getenv("AMADEUS_CLIENT_SECRET", "")
    
    # RapidAPI
    RAPIDAPI_KEY: str = os.getenv("RAPIDAPI_KEY", "")
    
    # OpenWeatherMap
    OPENWEATHER_API_KEY: str = os.getenv("OPENWEATHER_API_KEY", "")
    
    # Google Maps
    GOOGLE_MAPS_API_KEY: str = os.getenv("GOOGLE_MAPS_API_KEY", "")
    
    # Agent settings
    AGENT_TEMPERATURE: float = 0.0
    AGENT_MAX_ITERATIONS: int = 10
    AGENT_VERBOSE: bool = True
    
    @classmethod
    def validate_required_keys(cls) -> bool:
        """Validate that all required API keys are present."""
        required_keys = [
            cls.OPENAI_API_KEY,
            cls.AMADEUS_CLIENT_ID,
            cls.AMADEUS_CLIENT_SECRET,
            cls.RAPIDAPI_KEY,
            cls.OPENWEATHER_API_KEY,
        ]
        
        missing_keys = [key for key in required_keys if not key]
        
        if missing_keys:
            print(f"Missing required API keys. Please check your .env file.")
            return False
        
        return True
    
    @classmethod
    def get_missing_keys(cls) -> list[str]:
        """Get list of missing API keys."""
        key_mapping = {
            cls.OPENAI_API_KEY: "OPENAI_API_KEY",
            cls.AMADEUS_CLIENT_ID: "AMADEUS_CLIENT_ID", 
            cls.AMADEUS_CLIENT_SECRET: "AMADEUS_CLIENT_SECRET",
            cls.RAPIDAPI_KEY: "RAPIDAPI_KEY",
            cls.OPENWEATHER_API_KEY: "OPENWEATHER_API_KEY",
        }
        
        return [name for key, name in key_mapping.items() if not key]


# Global config instance
config = Config()
