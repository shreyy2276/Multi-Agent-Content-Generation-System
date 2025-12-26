"""
Price Content Block - Transforms price data
into structured pricing content.
"""

from typing import Any, Dict
from logic_blocks.base_block import BaseContentBlock


class PriceBlock(BaseContentBlock):
    """
    Generates structured pricing content from product data.
    """
    
    def __init__(self):
        super().__init__("price_block")
    
    def generate(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate price content block.
        
        Args:
            product_data: Product data dictionary
            
        Returns:
            Structured price content
        """
        price_str = product_data.get("price", "")
        
        # Extract currency and amount
        currency, amount = self._parse_price(price_str)
        
        return {
            "block_type": "price",
            "title": "Pricing",
            "price": price_str,
            "currency": currency,
            "amount": amount,
            "formatted_price": self._format_price(currency, amount),
            "price_category": self._categorize_price(amount)
        }
    
    def _parse_price(self, price_str: str) -> tuple:
        """Parse price string into currency and amount."""
        # Extract currency symbol
        currency_symbols = {"₹": "INR", "$": "USD", "€": "EUR", "£": "GBP"}
        
        currency = "INR"  # default
        for symbol, curr in currency_symbols.items():
            if symbol in price_str:
                currency = curr
                break
        
        # Extract numeric amount
        import re
        numbers = re.findall(r'\d+', price_str.replace(",", ""))
        amount = float(numbers[0]) if numbers else 0.0
        
        return currency, amount
    
    def _format_price(self, currency: str, amount: float) -> str:
        """Format price for display."""
        currency_symbols = {"INR": "₹", "USD": "$", "EUR": "€", "GBP": "£"}
        symbol = currency_symbols.get(currency, currency)
        return f"{symbol}{amount:.0f}"
    
    def _categorize_price(self, amount: float) -> str:
        """Categorize price range."""
        if amount < 500:
            return "Budget-friendly"
        elif amount < 1500:
            return "Mid-range"
        elif amount < 3000:
            return "Premium"
        else:
            return "Luxury"

