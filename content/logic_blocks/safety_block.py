"""
Safety Content Block - Transforms safety and side effects data
into structured safety content.
"""

from typing import Any, Dict
from logic_blocks.base_block import BaseContentBlock


class SafetyBlock(BaseContentBlock):
    """
    Generates structured safety and side effects content.
    """
    
    def __init__(self):
        super().__init__("safety_block")
    
    def generate(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate safety content block.
        
        Args:
            product_data: Product data dictionary
            
        Returns:
            Structured safety content
        """
        side_effects = product_data.get("side_effects", "")
        skin_types = product_data.get("skin_types", [])
        
        # Determine safety level
        safety_level = self._assess_safety_level(side_effects)
        
        return {
            "block_type": "safety",
            "title": "Safety Information",
            "side_effects": side_effects,
            "safety_level": safety_level,
            "suitable_for": skin_types,
            "precautions": self._generate_precautions(side_effects, skin_types),
            "warning": self._generate_warning(side_effects)
        }
    
    def _assess_safety_level(self, side_effects: str) -> str:
        """Assess overall safety level based on side effects."""
        side_effects_lower = side_effects.lower()
        if "mild" in side_effects_lower:
            return "Generally Safe"
        if "severe" in side_effects_lower or "serious" in side_effects_lower:
            return "Use with Caution"
        return "Safe for Most Users"
    
    def _generate_precautions(self, side_effects: str, skin_types: list) -> list:
        """Generate precautionary advice."""
        precautions = []
        side_effects_lower = side_effects.lower()
        
        if "sensitive" in side_effects_lower:
            precautions.append("Patch test recommended for sensitive skin")
        
        if "tingling" in side_effects_lower:
            precautions.append("Mild tingling may occur initially")
        
        if "Oily" in skin_types or "Combination" in skin_types:
            precautions.append("Suitable for oily and combination skin types")
        
        return precautions
    
    def _generate_warning(self, side_effects: str) -> str:
        """Generate warning text if needed."""
        if "sensitive" in side_effects.lower():
            return "If irritation persists, discontinue use and consult a dermatologist."
        return ""

