"""
FAQ Page Template - Generates structured FAQ page JSON.
"""

from typing import Any, Dict
from templates.base_template import BaseTemplate


class FAQTemplate(BaseTemplate):
    """
    Template for FAQ page generation.
    Requires questions from QuestionGenerationAgent.
    """
    
    def __init__(self):
        super().__init__("faq_template")
        self.required_fields = ["questions", "product_name"]
        self.dependencies = []
    
    def render(self, product_data: Dict[str, Any],
               logic_blocks: Dict[str, Any],
               additional_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Render FAQ page template.
        
        Args:
            product_data: Parsed product data
            logic_blocks: Logic blocks (not required for FAQ)
            additional_data: Must contain "questions" from QuestionGenerationAgent
            
        Returns:
            Structured FAQ page JSON
        """
        if not additional_data or "questions" not in additional_data:
            raise ValueError("FAQ template requires questions in additional_data")
        
        questions_data = additional_data["questions"]
        all_questions = questions_data.get("all_questions", [])
        
        # Select at least 5 questions for FAQ
        faq_questions = all_questions[:max(5, len(all_questions))]
        
        # Organize by category
        faq_by_category = {}
        for q in faq_questions:
            category = q["category"]
            if category not in faq_by_category:
                faq_by_category[category] = []
            faq_by_category[category].append({
                "question": q["question"],
                "answer": q["answer"]
            })
        
        return {
            "page_type": "faq",
            "product_name": product_data["name"],
            "metadata": {
                "total_questions": len(faq_questions),
                "categories": list(faq_by_category.keys()),
                "generated_at": self._get_timestamp()
            },
            "faq_sections": [
                {
                    "category": category,
                    "questions": questions
                }
                for category, questions in faq_by_category.items()
            ],
            "all_questions": [
                {
                    "id": i + 1,
                    "category": q["category"],
                    "question": q["question"],
                    "answer": q["answer"]
                }
                for i, q in enumerate(faq_questions)
            ]
        }
    
    def _get_timestamp(self) -> str:
        """Get current timestamp string."""
        from datetime import datetime
        return datetime.now().isoformat()

