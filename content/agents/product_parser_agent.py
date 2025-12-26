"""
Product Parser Agent - Responsible for parsing raw product data
into a clean, validated internal model.
"""

from typing import Any, Dict
from agents.base_agent import BaseAgent


class ProductParserAgent(BaseAgent):
    """
    Agent responsible for parsing and validating product data.
    Converts raw input into a structured internal representation.
    """
    
    def __init__(self):
        super().__init__("ProductParserAgent")
    
    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse raw product data into clean internal model.
        
        Args:
            input_data: Raw product data dictionary
            
        Returns:
            Parsed and validated product model
        """
        if not self.validate_input(input_data, ["product_name", "concentration", 
                                                  "skin_type", "key_ingredients", 
                                                  "benefits", "how_to_use", 
                                                  "side_effects", "price"]):
            raise ValueError("Missing required product data fields")
        
        # Normalize and structure the data
        parsed_product = {
            "name": str(input_data["product_name"]).strip(),
            "concentration": str(input_data["concentration"]).strip(),
            "skin_types": self._normalize_list(input_data["skin_type"]),
            "ingredients": self._normalize_list(input_data["key_ingredients"]),
            "benefits": self._normalize_list(input_data["benefits"]),
            "usage_instructions": str(input_data["how_to_use"]).strip(),
            "side_effects": str(input_data["side_effects"]).strip(),
            "price": str(input_data["price"]).strip(),
            "metadata": {
                "ingredient_count": len(self._normalize_list(input_data["key_ingredients"])),
                "benefit_count": len(self._normalize_list(input_data["benefits"])),
                "skin_type_count": len(self._normalize_list(input_data["skin_type"]))
            }
        }
        
        return {
            "status": "success",
            "parsed_product": parsed_product,
            "agent": self.agent_name
        }
    
    def _normalize_list(self, value: Any) -> list:
        """
        Normalize input to a list format.
        
        Args:
            value: Input that may be list or string
            
        Returns:
            List of strings
        """
        if isinstance(value, list):
            return [str(item).strip() for item in value]
        elif isinstance(value, str):
            return [item.strip() for item in value.split(",")]
        else:
            return [str(value)]

