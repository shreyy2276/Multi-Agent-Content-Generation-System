"""
Ingredients Content Block - Transforms ingredients data
into structured ingredients content.
"""

from typing import Any, Dict
from logic_blocks.base_block import BaseContentBlock


class IngredientsBlock(BaseContentBlock):
    """
    Generates structured ingredients content from product data.
    """
    
    def __init__(self):
        super().__init__("ingredients_block")
    
    def generate(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate ingredients content block.
        
        Args:
            product_data: Product data dictionary
            
        Returns:
            Structured ingredients content
        """
        ingredients = product_data.get("ingredients", [])
        concentration = product_data.get("concentration", "")
        
        return {
            "block_type": "ingredients",
            "title": "Key Ingredients",
            "ingredients_list": ingredients,
            "ingredients_count": len(ingredients),
            "concentration": concentration,
            "formatted_list": self._format_ingredients(ingredients),
            "active_ingredients": self._identify_active_ingredients(ingredients, concentration)
        }
    
    def _format_ingredients(self, ingredients: list) -> str:
        """Format ingredients list into readable text."""
        if not ingredients:
            return ""
        return ", ".join(ingredients)
    
    def _identify_active_ingredients(self, ingredients: list, concentration: str) -> list:
        """Identify active ingredients based on concentration info."""
        active = []
        concentration_lower = concentration.lower()
        for ingredient in ingredients:
            if ingredient.lower() in concentration_lower:
                active.append(ingredient)
        return active if active else ingredients

