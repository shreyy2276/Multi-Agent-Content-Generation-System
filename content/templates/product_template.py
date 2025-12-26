"""
Product Description Page Template - Generates structured product page JSON.
"""

from typing import Any, Dict
from templates.base_template import BaseTemplate


class ProductTemplate(BaseTemplate):
    """
    Template for product description page generation.
    Requires multiple logic blocks.
    """
    
    def __init__(self):
        super().__init__("product_template")
        self.required_fields = ["name", "concentration", "ingredients", "benefits"]
        self.dependencies = ["benefits_block", "usage_block", "safety_block", 
                           "price_block", "ingredients_block"]
    
    def render(self, product_data: Dict[str, Any],
               logic_blocks: Dict[str, Any],
               additional_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Render product description page template.
        
        Args:
            product_data: Parsed product data
            logic_blocks: Dictionary of generated logic blocks
            additional_data: Optional additional data
            
        Returns:
            Structured product page JSON
        """
        if not self.validate_dependencies(logic_blocks):
            missing = [d for d in self.dependencies if d not in logic_blocks]
            raise ValueError(f"Missing required logic blocks: {missing}")
        
        benefits_block = logic_blocks["benefits_block"]
        usage_block = logic_blocks["usage_block"]
        safety_block = logic_blocks["safety_block"]
        price_block = logic_blocks["price_block"]
        ingredients_block = logic_blocks["ingredients_block"]
        
        return {
            "page_type": "product_description",
            "product": {
                "name": product_data["name"],
                "concentration": product_data["concentration"],
                "metadata": product_data.get("metadata", {})
            },
            "sections": {
                "overview": {
                    "title": "Product Overview",
                    "description": self._generate_overview(product_data)
                },
                "ingredients": {
                    "title": ingredients_block["title"],
                    "ingredients_list": ingredients_block["ingredients_list"],
                    "concentration": ingredients_block["concentration"],
                    "formatted_list": ingredients_block["formatted_list"],
                    "active_ingredients": ingredients_block["active_ingredients"]
                },
                "benefits": {
                    "title": benefits_block["title"],
                    "benefits_list": benefits_block["benefits_list"],
                    "formatted_text": benefits_block["formatted_text"],
                    "primary_benefit": benefits_block["primary_benefit"]
                },
                "usage": {
                    "title": usage_block["title"],
                    "full_instructions": usage_block["full_instructions"],
                    "frequency": usage_block["frequency"],
                    "timing": usage_block["timing"],
                    "amount": usage_block["amount"],
                    "steps": usage_block["steps"]
                },
                "safety": {
                    "title": safety_block["title"],
                    "side_effects": safety_block["side_effects"],
                    "safety_level": safety_block["safety_level"],
                    "suitable_for": safety_block["suitable_for"],
                    "precautions": safety_block["precautions"],
                    "warning": safety_block["warning"]
                },
                "pricing": {
                    "title": price_block["title"],
                    "price": price_block["price"],
                    "formatted_price": price_block["formatted_price"],
                    "currency": price_block["currency"],
                    "price_category": price_block["price_category"]
                }
            },
            "metadata": {
                "generated_at": self._get_timestamp(),
                "skin_types": product_data["skin_types"],
                "total_sections": 6
            }
        }
    
    def _generate_overview(self, product_data: Dict[str, Any]) -> str:
        """Generate product overview description."""
        return (
            f"{product_data['name']} is a {product_data['concentration']} serum "
            f"formulated for {', '.join(product_data['skin_types'])} skin types. "
            f"It features {', '.join(product_data['ingredients'])} to deliver "
            f"{', '.join(product_data['benefits'])} benefits."
        )
    
    def _get_timestamp(self) -> str:
        """Get current timestamp string."""
        from datetime import datetime
        return datetime.now().isoformat()

