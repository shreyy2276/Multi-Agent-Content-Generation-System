"""
Base Template class defining the interface for all content templates.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List


class BaseTemplate(ABC):
    """
    Abstract base class for content templates.
    Each template defines structure, fields, and formatting rules.
    """
    
    def __init__(self, template_name: str):
        self.template_name = template_name
        self.required_fields = []
        self.dependencies = []  # List of required logic blocks
    
    @abstractmethod
    def render(self, product_data: Dict[str, Any], 
               logic_blocks: Dict[str, Any],
               additional_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Render template into final structured output.
        
        Args:
            product_data: Parsed product data
            logic_blocks: Dictionary of generated logic blocks
            additional_data: Any additional data needed (questions, comparisons, etc.)
            
        Returns:
            Structured JSON-ready dictionary
        """
        pass
    
    def validate_dependencies(self, logic_blocks: Dict[str, Any]) -> bool:
        """
        Validate that all required logic blocks are present.
        
        Args:
            logic_blocks: Dictionary of logic blocks
            
        Returns:
            True if all dependencies are satisfied
        """
        return all(dep in logic_blocks for dep in self.dependencies)

