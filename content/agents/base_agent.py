"""
Base Agent class defining the interface for all agents in the system.
Each agent has a single responsibility, defined inputs/outputs, and no global state.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAgent(ABC):
    """
    Abstract base class for all agents.
    Enforces single responsibility principle and clear input/output contracts.
    """
    
    def __init__(self, agent_name: str):
        """
        Initialize agent with a name.
        
        Args:
            agent_name: Unique identifier for this agent
        """
        self.agent_name = agent_name
    
    @abstractmethod
    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the agent's primary responsibility.
        
        Args:
            input_data: Structured input data for this agent
            
        Returns:
            Structured output data from this agent
        """
        pass
    
    def validate_input(self, input_data: Dict[str, Any], required_keys: list) -> bool:
        """
        Validate that input contains required keys.
        
        Args:
            input_data: Input dictionary to validate
            required_keys: List of required key names
            
        Returns:
            True if all required keys are present
        """
        return all(key in input_data for key in required_keys)

