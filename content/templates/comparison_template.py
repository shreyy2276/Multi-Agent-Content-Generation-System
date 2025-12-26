"""
Comparison Page Template - Generates structured comparison page JSON.
"""

from typing import Any, Dict
from templates.base_template import BaseTemplate


class ComparisonTemplate(BaseTemplate):
    """
    Template for product comparison page generation.
    Requires comparison data from ComparisonAgent.
    """
    
    def __init__(self):
        super().__init__("comparison_template")
        self.required_fields = ["comparison"]
        self.dependencies = []
    
    def render(self, product_data: Dict[str, Any],
               logic_blocks: Dict[str, Any],
               additional_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Render comparison page template.
        
        Args:
            product_data: Parsed product data (Product A)
            logic_blocks: Logic blocks (optional for comparison)
            additional_data: Must contain "comparison" from ComparisonAgent
            
        Returns:
            Structured comparison page JSON
        """
        if not additional_data or "comparison" not in additional_data:
            raise ValueError("Comparison template requires comparison data in additional_data")
        
        comparison_data = additional_data["comparison"]
        product_a = comparison_data["product_a"]
        product_b = comparison_data["product_b"]
        comparison_points = comparison_data["comparison_points"]
        
        return {
            "page_type": "comparison",
            "products": {
                "product_a": {
                    "name": product_a["name"],
                    "concentration": product_a["concentration"],
                    "price": product_a["price"],
                    "skin_types": product_a["skin_types"],
                    "key_ingredients": product_a["ingredients"],
                    "benefits": product_a["benefits"]
                },
                "product_b": {
                    "name": product_b["name"],
                    "concentration": product_b["concentration"],
                    "price": product_b["price"],
                    "skin_types": product_b["skin_types"],
                    "key_ingredients": product_b["ingredients"],
                    "benefits": product_b["benefits"]
                }
            },
            "comparison_matrix": {
                "price": {
                    "product_a_value": comparison_points["price"]["product_a"],
                    "product_b_value": comparison_points["price"]["product_b"],
                    "analysis": comparison_points["price"]["difference"]
                },
                "concentration": {
                    "product_a_value": comparison_points["concentration"]["product_a"],
                    "product_b_value": comparison_points["concentration"]["product_b"],
                    "analysis": comparison_points["concentration"]["analysis"]
                },
                "ingredients": {
                    "product_a_ingredients": comparison_points["ingredients"]["product_a"],
                    "product_b_ingredients": comparison_points["ingredients"]["product_b"],
                    "common_ingredients": comparison_points["ingredients"]["common"],
                    "unique_to_a": comparison_points["ingredients"]["unique_to_a"],
                    "unique_to_b": comparison_points["ingredients"]["unique_to_b"]
                },
                "benefits": {
                    "product_a_benefits": comparison_points["benefits"]["product_a"],
                    "product_b_benefits": comparison_points["benefits"]["product_b"],
                    "analysis": comparison_points["benefits"]["analysis"]
                },
                "skin_types": {
                    "product_a_targets": comparison_points["skin_types"]["product_a"],
                    "product_b_targets": comparison_points["skin_types"]["product_b"],
                    "overlap": comparison_points["skin_types"]["overlap"],
                    "analysis": comparison_points["skin_types"]["analysis"]
                },
                "usage": {
                    "product_a_usage": comparison_points["usage"]["product_a"],
                    "product_b_usage": comparison_points["usage"]["product_b"],
                    "analysis": comparison_points["usage"]["analysis"]
                }
            },
            "winners": comparison_data["winner_by_category"],
            "recommendation": comparison_data["recommendation"],
            "metadata": {
                "generated_at": self._get_timestamp(),
                "comparison_categories": list(comparison_points.keys())
            }
        }
    
    def _get_timestamp(self) -> str:
        """Get current timestamp string."""
        from datetime import datetime
        return datetime.now().isoformat()

