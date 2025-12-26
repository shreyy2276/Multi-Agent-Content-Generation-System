"""
Comparison Agent - Creates a fictional Product B and compares
it with the input product (Product A).
"""

from typing import Any, Dict
from agents.base_agent import BaseAgent


class ComparisonAgent(BaseAgent):
    """
    Agent responsible for creating a fictional comparison product
    and generating structured comparison content.
    """
    
    def __init__(self):
        super().__init__("ComparisonAgent")
        self.fictional_product_b = self._create_fictional_product()
    
    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate comparison between Product A and fictional Product B.
        
        Args:
            input_data: Must contain "parsed_product" (Product A)
            
        Returns:
            Structured comparison data
        """
        if not self.validate_input(input_data, ["parsed_product"]):
            raise ValueError("Missing parsed_product in input")
        
        product_a = input_data["parsed_product"]
        product_b = self.fictional_product_b
        
        comparison = {
            "product_a": product_a,
            "product_b": product_b,
            "comparison_points": self._generate_comparison_points(product_a, product_b),
            "winner_by_category": self._determine_winners(product_a, product_b),
            "recommendation": self._generate_recommendation(product_a, product_b)
        }
        
        return {
            "status": "success",
            "comparison": comparison,
            "agent": self.agent_name
        }
    
    def _create_fictional_product(self) -> Dict[str, Any]:
        """
        Create a fictional Product B for comparison.
        Must be realistic and structured similarly to Product A.
        """
        return {
            "name": "RadiantGlow Vitamin C Serum",
            "concentration": "15% Vitamin C",
            "skin_types": ["Normal", "Dry"],
            "ingredients": ["Vitamin C", "Niacinamide", "Vitamin E"],
            "benefits": ["Anti-aging", "Hydration", "Even skin tone"],
            "usage_instructions": "Apply 3-4 drops in the evening after cleansing",
            "side_effects": "May cause dryness in some users",
            "price": "₹899",
            "metadata": {
                "ingredient_count": 3,
                "benefit_count": 3,
                "skin_type_count": 2
            }
        }
    
    def _generate_comparison_points(self, product_a: Dict, product_b: Dict) -> Dict[str, Any]:
        """Generate detailed comparison points."""
        return {
            "price": {
                "product_a": product_a["price"],
                "product_b": product_b["price"],
                "difference": self._compare_prices(product_a["price"], product_b["price"])
            },
            "concentration": {
                "product_a": product_a["concentration"],
                "product_b": product_b["concentration"],
                "analysis": self._compare_concentrations(product_a["concentration"], product_b["concentration"])
            },
            "ingredients": {
                "product_a": product_a["ingredients"],
                "product_b": product_b["ingredients"],
                "common": list(set(product_a["ingredients"]) & set(product_b["ingredients"])),
                "unique_to_a": list(set(product_a["ingredients"]) - set(product_b["ingredients"])),
                "unique_to_b": list(set(product_b["ingredients"]) - set(product_a["ingredients"]))
            },
            "benefits": {
                "product_a": product_a["benefits"],
                "product_b": product_b["benefits"],
                "analysis": f"Product A focuses on {', '.join(product_a['benefits'])}, while Product B emphasizes {', '.join(product_b['benefits'])}."
            },
            "skin_types": {
                "product_a": product_a["skin_types"],
                "product_b": product_b["skin_types"],
                "overlap": list(set(product_a["skin_types"]) & set(product_b["skin_types"])),
                "analysis": self._compare_skin_types(product_a["skin_types"], product_b["skin_types"])
            },
            "usage": {
                "product_a": product_a["usage_instructions"],
                "product_b": product_b["usage_instructions"],
                "analysis": f"Product A is designed for morning use, while Product B is recommended for evening application."
            }
        }
    
    def _compare_prices(self, price_a: str, price_b: str) -> str:
        """Compare prices and return analysis."""
        import re
        amount_a = float(re.findall(r'\d+', price_a.replace(",", ""))[0])
        amount_b = float(re.findall(r'\d+', price_b.replace(",", ""))[0])
        
        diff = abs(amount_b - amount_a)
        if amount_a < amount_b:
            return f"Product A is ₹{diff:.0f} more affordable"
        elif amount_b < amount_a:
            return f"Product B is ₹{diff:.0f} more affordable"
        return "Both products are similarly priced"
    
    def _compare_concentrations(self, conc_a: str, conc_b: str) -> str:
        """Compare concentrations."""
        import re
        percent_a = float(re.findall(r'\d+', conc_a)[0]) if re.findall(r'\d+', conc_a) else 0
        percent_b = float(re.findall(r'\d+', conc_b)[0]) if re.findall(r'\d+', conc_b) else 0
        
        if percent_b > percent_a:
            return f"Product B has a higher concentration ({percent_b}% vs {percent_a}%), which may be more potent but also potentially more irritating."
        elif percent_a > percent_b:
            return f"Product A has a higher concentration ({percent_a}% vs {percent_b}%)."
        return "Both products have similar concentrations."
    
    def _compare_skin_types(self, types_a: list, types_b: list) -> str:
        """Compare target skin types."""
        overlap = set(types_a) & set(types_b)
        if overlap:
            return f"Both products work for {', '.join(overlap)} skin. Product A targets {', '.join(types_a)}, while Product B targets {', '.join(types_b)}."
        return f"Product A is designed for {', '.join(types_a)} skin, while Product B targets {', '.join(types_b)} skin."
    
    def _determine_winners(self, product_a: Dict, product_b: Dict) -> Dict[str, str]:
        """Determine winner for each comparison category."""
        winners = {}
        
        # Price winner (lower is better)
        import re
        price_a = float(re.findall(r'\d+', product_a["price"].replace(",", ""))[0])
        price_b = float(re.findall(r'\d+', product_b["price"].replace(",", ""))[0])
        winners["price"] = "Product A" if price_a < price_b else "Product B"
        
        # Concentration winner (context-dependent)
        conc_a = float(re.findall(r'\d+', product_a["concentration"])[0]) if re.findall(r'\d+', product_a["concentration"]) else 0
        conc_b = float(re.findall(r'\d+', product_b["concentration"])[0]) if re.findall(r'\d+', product_b["concentration"]) else 0
        winners["concentration"] = "Product B" if conc_b > conc_a else "Product A"
        
        # Ingredients winner (more diverse)
        winners["ingredients"] = "Product B" if len(product_b["ingredients"]) > len(product_a["ingredients"]) else "Product A"
        
        return winners
    
    def _generate_recommendation(self, product_a: Dict, product_b: Dict) -> str:
        """Generate overall recommendation."""
        return (
            f"Choose {product_a['name']} if you have {', '.join(product_a['skin_types'])} skin and prefer morning application. "
            f"Choose {product_b['name']} if you have {', '.join(product_b['skin_types'])} skin and prefer evening application. "
            f"Both products offer quality formulations at their respective price points."
        )

