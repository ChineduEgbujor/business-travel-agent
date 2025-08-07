"""Business Travel Agent using LangChain."""

from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from typing import List, Optional

from ..tools.weather_tool import weather_tool 
from ..tools.flight_tool import flight_tool
from ..tools.hotel_tool import hotel_tool
from ..tools.transport_tool import transport_tool
from ..tools.optimization_tool import optimization_tool
from ..utils.config import config


class InMemoryHistory(BaseChatMessageHistory):
    """In-memory implementation of chat message history."""
    
    def __init__(self):
        self.messages: List[BaseMessage] = []
    
    def add_message(self, message: BaseMessage) -> None:
        """Add a message to the history."""
        self.messages.append(message)
    
    def clear(self) -> None:
        """Clear the message history."""
        self.messages = []


class BusinessTravelAgent:
    """Intelligent business travel planning assistant."""
    
    def __init__(self, temperature: float = 0.0, verbose: bool = True):
        """Initialize the Business Travel Agent.
        
        Args:
            temperature: LLM temperature for response generation
            verbose: Whether to show detailed execution steps
        """
        self.temperature = temperature
        self.verbose = verbose
        self.tools = self._setup_tools()
        self.message_history = InMemoryHistory()
        self.agent_executor = self._setup_agent()
    
    def _setup_tools(self) -> List[Tool]:
        """Setup all available tools for the agent."""
        return [
            weather_tool,
            flight_tool,
            hotel_tool,
            transport_tool,
            optimization_tool
        ]
    
    def _setup_agent(self) -> AgentExecutor:
        """Setup the LangChain agent with tools and memory."""
        # Validate API keys before creating agent
        if not config.validate_required_keys():
            missing_keys = config.get_missing_keys()
            raise ValueError(f"Missing required API keys: {', '.join(missing_keys)}")
        
        # Initialize the LLM
        # llm = ChatOpenAI(
        #     temperature=self.temperature,
        #     openai_api_key=config.OPENAI_API_KEY
        # )
        llm = ChatGoogleGenerativeAI(
    model=config.GEMINI_MODEL,
    temperature=self.temperature,
    google_api_key=config.GOOGLE_API_KEY
)
        
        # Create the prompt template
        prompt_template = """You are a professional business travel planning assistant. Your goal is to plan optimal business trips by following this systematic approach:

1. **Weather Check**: First, always check the weather forecast for the destination to understand conditions
2. **Flight Search**: Search for flights within the specified budget, considering business traveler preferences
3. **Hotel Selection**: Find suitable hotels that account for weather conditions and business needs
4. **Transportation**: Plan efficient ground transportation between airport and hotel
5. **Optimization**: Finally, optimize the complete itinerary for cost-effectiveness and convenience

**Important Guidelines:**
- Always consider budget constraints throughout the planning process
- Factor in weather conditions when making hotel and activity recommendations
- Prioritize convenience and reliability for business travelers
- Provide alternatives when primary options are unavailable
- Include practical business travel tips and considerations

You have access to the following tools:
{tools}

Tool names: {tool_names}

Current conversation:
{chat_history}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

        prompt = PromptTemplate(
            input_variables=["tools", "tool_names", "chat_history", "input", "agent_scratchpad"],
            template=prompt_template
        )
        
        # Create the agent
        agent = create_react_agent(
            llm=llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # Create the agent executor
        return AgentExecutor.from_agent_and_tools(
            agent=agent,
            tools=self.tools,
            verbose=self.verbose,
            max_iterations=config.AGENT_MAX_ITERATIONS,
            handle_parsing_errors=True
        )
    
    def plan_trip(self, request: str) -> str:
        """Plan a business trip based on the user's request.
        
        Args:
            request: Natural language trip planning request
            
        Returns:
            Comprehensive travel plan and recommendations
        """
        try:
            # Store the conversation in our simple history
            self.message_history.add_message(HumanMessage(content=request))
            
            # Format chat history for the prompt
            chat_history_str = ""
            for msg in self.message_history.messages[-10:]:  # Keep last 10 messages
                if isinstance(msg, HumanMessage):
                    chat_history_str += f"Human: {msg.content}\n"
                elif isinstance(msg, AIMessage):
                    chat_history_str += f"Assistant: {msg.content}\n"
            
            result = self.agent_executor.invoke({
                "input": request,
                "chat_history": chat_history_str
            })
            
            # Store the response
            self.message_history.add_message(AIMessage(content=result["output"]))
            
            return result["output"]
        except Exception as e:
            return f"Error planning trip: {str(e)}"
    
    def get_conversation_history(self) -> List[BaseMessage]:
        """Get the conversation history from memory."""
        return self.message_history.messages
    
    def clear_memory(self) -> None:
        """Clear the conversation memory."""
        self.message_history.clear()
    
    def add_custom_tool(self, tool: Tool) -> None:
        """Add a custom tool to the agent.
        
        Args:
            tool: LangChain Tool to add to the agent
        """
        self.tools.append(tool)
        # Recreate agent with new tools
        self.agent_executor = self._setup_agent()


# Convenience function for quick usage
def create_business_travel_agent(
    temperature: float = 0.0, 
    verbose: bool = True
) -> BusinessTravelAgent:
    """Create a BusinessTravelAgent instance with default settings.
    
    Args:
        temperature: LLM temperature for response generation
        verbose: Whether to show detailed execution steps
        
    Returns:
        Configured BusinessTravelAgent instance
    """
    return BusinessTravelAgent(temperature=temperature, verbose=verbose)
