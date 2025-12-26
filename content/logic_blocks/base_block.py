"""
Base class for content logic blocks.
Each block is a pure function that transforms data into content.
"""

from typing import Any, Dict
from abc import ABC, abstractmethod


class BaseContentBlock(ABC):
    """
    Abstract base class for content logic blocks.
    Each block is responsible for a specific content transformation.
    """
    
    def __init__(self, block_name: str):
        self.block_name = block_name
    
    @abstractmethod
    def generate(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate content block from product data.
        
        Args:
            product_data: Structured product data
            
        Returns:
            Generated content block
        """
        pass

