"""
Question Generation Agent - Generates categorized user questions
based on product data.
"""

from typing import Any, Dict, List
from agents.base_agent import BaseAgent


class QuestionGenerationAgent(BaseAgent):
    """
    Agent responsible for generating categorized user questions
    from product data. Generates at least 15 questions across
    multiple categories.
    """
    
    def __init__(self):
        super().__init__("QuestionGenerationAgent")
        self.question_templates = self._initialize_templates()
    
    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate categorized questions from product data.
        
        Args:
            input_data: Must contain "parsed_product" from ProductParserAgent
            
        Returns:
            Dictionary with categorized questions
        """
        if not self.validate_input(input_data, ["parsed_product"]):
            raise ValueError("Missing parsed_product in input")
        
        product = input_data["parsed_product"]
        
        # Generate questions for each category
        questions = {
            "informational": self._generate_informational_questions(product),
            "safety": self._generate_safety_questions(product),
            "usage": self._generate_usage_questions(product),
            "purchase": self._generate_purchase_questions(product),
            "comparison": self._generate_comparison_questions(product),
            "ingredients": self._generate_ingredients_questions(product)
        }
        
        # Flatten and count
        all_questions = []
        for category, q_list in questions.items():
            for q in q_list:
                all_questions.append({
                    "category": category,
                    "question": q["question"],
                    "answer": q["answer"]
                })
        
        return {
            "status": "success",
            "questions_by_category": questions,
            "all_questions": all_questions,
            "total_count": len(all_questions),
            "agent": self.agent_name
        }
    
    def _initialize_templates(self) -> Dict[str, List[Dict]]:
        """Initialize question templates for each category."""
        return {
            "informational": [],
            "safety": [],
            "usage": [],
            "purchase": [],
            "comparison": [],
            "ingredients": []
        }
    
    def _generate_informational_questions(self, product: Dict) -> List[Dict]:
        """Generate informational questions."""
        questions = [
            {
                "question": f"What is {product['name']}?",
                "answer": f"{product['name']} is a {product['concentration']} serum designed for {', '.join(product['skin_types'])} skin types."
            },
            {
                "question": f"Who should use {product['name']}?",
                "answer": f"{product['name']} is suitable for {', '.join(product['skin_types'])} skin types looking for {', '.join(product['benefits'])} benefits."
            },
            {
                "question": f"What are the main benefits of {product['name']}?",
                "answer": f"The main benefits include: {', '.join(product['benefits'])}."
            }
        ]
        return questions
    
    def _generate_safety_questions(self, product: Dict) -> List[Dict]:
        """Generate safety-related questions."""
        questions = [
            {
                "question": f"Are there any side effects of {product['name']}?",
                "answer": f"{product['side_effects']}"
            },
            {
                "question": f"Is {product['name']} safe for sensitive skin?",
                "answer": f"{product['name']} may cause {product['side_effects']}. It's recommended to do a patch test before full application."
            },
            {
                "question": f"What should I do if I experience irritation?",
                "answer": "If you experience persistent irritation, discontinue use and consult a dermatologist."
            }
        ]
        return questions
    
    def _generate_usage_questions(self, product: Dict) -> List[Dict]:
        """Generate usage-related questions."""
        questions = [
            {
                "question": f"How do I use {product['name']}?",
                "answer": f"{product['usage_instructions']}"
            },
            {
                "question": f"When should I apply {product['name']}?",
                "answer": f"{product['usage_instructions']}"
            },
            {
                "question": f"How often should I use {product['name']}?",
                "answer": f"Apply {product['name']} {product['usage_instructions']}"
            },
            {
                "question": f"Can I use {product['name']} with other skincare products?",
                "answer": f"Yes, {product['name']} can be used as part of your skincare routine. {product['usage_instructions']}"
            }
        ]
        return questions
    
    def _generate_purchase_questions(self, product: Dict) -> List[Dict]:
        """Generate purchase-related questions."""
        questions = [
            {
                "question": f"What is the price of {product['name']}?",
                "answer": f"{product['name']} is priced at {product['price']}."
            },
            {
                "question": f"Where can I buy {product['name']}?",
                "answer": f"{product['name']} is available through authorized retailers and online platforms."
            },
            {
                "question": f"Is {product['name']} worth the price?",
                "answer": f"At {product['price']}, {product['name']} offers {', '.join(product['benefits'])} benefits with {product['concentration']}, making it a good value for its category."
            }
        ]
        return questions
    
    def _generate_comparison_questions(self, product: Dict) -> List[Dict]:
        """Generate comparison-related questions."""
        questions = [
            {
                "question": f"How does {product['name']} compare to other Vitamin C serums?",
                "answer": f"{product['name']} contains {product['concentration']} and is formulated for {', '.join(product['skin_types'])} skin types."
            },
            {
                "question": f"What makes {product['name']} different from other serums?",
                "answer": f"{product['name']} features {product['concentration']} and includes {', '.join(product['ingredients'])} for targeted {', '.join(product['benefits'])} benefits."
            }
        ]
        return questions
    
    def _generate_ingredients_questions(self, product: Dict) -> List[Dict]:
        """Generate ingredients-related questions."""
        questions = [
            {
                "question": f"What are the key ingredients in {product['name']}?",
                "answer": f"The key ingredients in {product['name']} are: {', '.join(product['ingredients'])}."
            },
            {
                "question": f"What is the concentration of Vitamin C in {product['name']}?",
                "answer": f"{product['name']} contains {product['concentration']}."
            },
            {
                "question": f"Does {product['name']} contain Hyaluronic Acid?",
                "answer": f"Yes, {product['name']} contains Hyaluronic Acid along with {', '.join([i for i in product['ingredients'] if i != 'Hyaluronic Acid'])}."
            } if "Hyaluronic Acid" in product['ingredients'] else {
                "question": f"What active ingredients does {product['name']} contain?",
                "answer": f"{product['name']} contains {', '.join(product['ingredients'])}."
            }
        ]
        return questions

