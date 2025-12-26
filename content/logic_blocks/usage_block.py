"""
Usage Content Block - Transforms usage instructions
into structured usage content.
"""

from typing import Any, Dict
from logic_blocks.base_block import BaseContentBlock


class UsageBlock(BaseContentBlock):
    """
    Generates structured usage instructions from product data.
    """
    
    def __init__(self):
        super().__init__("usage_block")
    
    def generate(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate usage content block.
        
        Args:
            product_data: Product data dictionary
            
        Returns:
            Structured usage content
        """
        usage_text = product_data.get("usage_instructions", "")
        
        # Extract key information
        frequency = self._extract_frequency(usage_text)
        timing = self._extract_timing(usage_text)
        amount = self._extract_amount(usage_text)
        
        return {
            "block_type": "usage",
            "title": "How to Use",
            "full_instructions": usage_text,
            "frequency": frequency,
            "timing": timing,
            "amount": amount,
            "steps": self._parse_steps(usage_text)
        }
    
    def _extract_frequency(self, text: str) -> str:
        """Extract frequency information from usage text."""
        text_lower = text.lower()
        if "morning" in text_lower or "daily" in text_lower:
            return "Daily"
        if "twice" in text_lower:
            return "Twice daily"
        return "As directed"
    
    def _extract_timing(self, text: str) -> str:
        """Extract timing information."""
        text_lower = text.lower()
        if "morning" in text_lower:
            return "Morning"
        if "evening" in text_lower or "night" in text_lower:
            return "Evening"
        return "Anytime"
    
    def _extract_amount(self, text: str) -> str:
        """Extract amount information."""
        text_lower = text.lower()
        if "drops" in text_lower:
            if "2-3" in text_lower or "2–3" in text_lower:
                return "2-3 drops"
            if "1-2" in text_lower or "1–2" in text_lower:
                return "1-2 drops"
        return "As needed"
    
    def _parse_steps(self, text: str) -> list:
        """Parse usage text into step-by-step instructions."""
        steps = []
        if "before sunscreen" in text.lower():
            steps.append("Apply serum to clean skin")
            steps.append("Use before applying sunscreen")
        else:
            steps.append(text)
        return steps

