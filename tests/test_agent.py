"""Tests for travel agent functionality."""

import pytest
import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.agents.travel_agent import BusinessTravelAgent
from src.utils.config import config


class TestBusinessTravelAgent:
    """Test cases for the BusinessTravelAgent class."""
    
    def test_agent_initialization(self):
        """Test that the agent can be initialized properly."""
        # Skip if API keys are missing
        if not config.validate_required_keys():
            pytest.skip("API keys not configured")
        
        agent = BusinessTravelAgent()
        assert agent is not None
        assert len(agent.tools) == 5  # Should have 5 tools
    
    def test_tool_count(self):
        """Test that all expected tools are loaded."""
        if not config.validate_required_keys():
            pytest.skip("API keys not configured")
            
        agent = BusinessTravelAgent()
        tool_names = [tool.name for tool in agent.tools]
        
        expected_tools = [
            "check_weather",
            "search_flights",
            "search_hotels",
            "plan_transport",
            "optimize_itinerary"
        ]
        
        for tool_name in expected_tools:
            assert tool_name in tool_names
    
    def test_memory_functionality(self):
        """Test that conversation memory works."""
        if not config.validate_required_keys():
            pytest.skip("API keys not configured")
            
        agent = BusinessTravelAgent()
        
        # Initially should have no memory
        assert len(agent.get_conversation_history()) == 0
        
        # Clear memory should work
        agent.clear_memory()
        assert len(agent.get_conversation_history()) == 0


# Mock tests that don't require API keys
class TestBusinessTravelAgentMocked:
    """Test cases using mocked dependencies."""
    
    def test_config_validation(self):
        """Test configuration validation."""
        # This test doesn't require actual API keys
        missing_keys = config.get_missing_keys()
        # Should be a list (empty if all keys present)
        assert isinstance(missing_keys, list)
    
    def test_import_structure(self):
        """Test that all modules can be imported."""
        try:
            from src.tools.weather_tool import weather_tool
            from src.tools.flight_tool import flight_tool
            from src.tools.hotel_tool import hotel_tool
            from src.tools.transport_tool import transport_tool
            from src.tools.optimization_tool import optimization_tool
            
            # All tools should be importable
            assert weather_tool is not None
            assert flight_tool is not None
            assert hotel_tool is not None
            assert transport_tool is not None
            assert optimization_tool is not None
            
        except ImportError as e:
            pytest.fail(f"Failed to import required modules: {e}")


if __name__ == "__main__":
    # Run tests
    pytest.main([__file__])
