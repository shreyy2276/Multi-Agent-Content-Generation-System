"""
Benefits Content Block - Transforms product benefits data
into structured benefits content.
"""

from typing import Any, Dict
from logic_blocks.base_block import BaseContentBlock


class BenefitsBlock(BaseContentBlock):
    """
    Generates structured benefits content from product data.
    """
    
    def __init__(self):
        super().__init__("benefits_block")
    
    def generate(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate benefits content block.
        
        Args:
            product_data: Product data dictionary
            
        Returns:
            Structured benefits content
        """
        benefits = product_data.get("benefits", [])
        
        return {
            "block_type": "benefits",
            "title": "Key Benefits",
            "benefits_list": benefits,
            "benefits_count": len(benefits),
            "primary_benefit": benefits[0] if benefits else None,
            "formatted_text": self._format_benefits(benefits)
        }
    
    def _format_benefits(self, benefits: list) -> str:
        """Format benefits list into readable text."""
        if not benefits:
            return ""
        return " • ".join(benefits)

