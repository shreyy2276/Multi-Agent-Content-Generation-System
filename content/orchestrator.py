"""
Orchestrator Agent - Controls the entire multi-agent pipeline flow.
Implements a DAG-based execution model with clear message passing.
"""

from typing import Any, Dict, List
import json
from agents.product_parser_agent import ProductParserAgent
from agents.question_generation_agent import QuestionGenerationAgent
from agents.comparison_agent import ComparisonAgent
from logic_blocks.benefits_block import BenefitsBlock
from logic_blocks.usage_block import UsageBlock
from logic_blocks.safety_block import SafetyBlock
from logic_blocks.price_block import PriceBlock
from logic_blocks.ingredients_block import IngredientsBlock
from templates.faq_template import FAQTemplate
from templates.product_template import ProductTemplate
from templates.comparison_template import ComparisonTemplate


class Orchestrator:
    """
    Main orchestrator that coordinates all agents and logic blocks
    in a pipeline execution flow.
    """
    
    def __init__(self):
        """Initialize orchestrator with all agents and components."""
        # Initialize agents
        self.product_parser = ProductParserAgent()
        self.question_generator = QuestionGenerationAgent()
        self.comparison_agent = ComparisonAgent()
        
        # Initialize logic blocks
        self.benefits_block = BenefitsBlock()
        self.usage_block = UsageBlock()
        self.safety_block = SafetyBlock()
        self.price_block = PriceBlock()
        self.ingredients_block = IngredientsBlock()
        
        # Initialize templates
        self.faq_template = FAQTemplate()
        self.product_template = ProductTemplate()
        self.comparison_template = ComparisonTemplate()
        
        # Execution state
        self.execution_state = {}
    
    def execute_pipeline(self, raw_product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the complete content generation pipeline.
        
        Pipeline Flow:
        1. Parse product data
        2. Generate logic blocks (parallelizable)
        3. Generate questions
        4. Generate comparison
        5. Render templates
        6. Generate outputs
        
        Args:
            raw_product_data: Raw input product data
            
        Returns:
            Dictionary containing all generated content
        """
        # Step 1: Parse product data
        print("Step 1: Parsing product data...")
        parse_result = self.product_parser.execute(raw_product_data)
        parsed_product = parse_result["parsed_product"]
        self.execution_state["parsed_product"] = parsed_product
        
        # Step 2: Generate content logic blocks (can be parallelized)
        print("Step 2: Generating content logic blocks...")
        logic_blocks = {
            "benefits_block": self.benefits_block.generate(parsed_product),
            "usage_block": self.usage_block.generate(parsed_product),
            "safety_block": self.safety_block.generate(parsed_product),
            "price_block": self.price_block.generate(parsed_product),
            "ingredients_block": self.ingredients_block.generate(parsed_product)
        }
        self.execution_state["logic_blocks"] = logic_blocks
        
        # Step 3: Generate questions
        print("Step 3: Generating categorized questions...")
        questions_result = self.question_generator.execute({
            "parsed_product": parsed_product
        })
        self.execution_state["questions"] = questions_result
        
        # Step 4: Generate comparison
        print("Step 4: Generating product comparison...")
        comparison_result = self.comparison_agent.execute({
            "parsed_product": parsed_product
        })
        self.execution_state["comparison"] = comparison_result["comparison"]
        
        # Step 5: Render templates
        print("Step 5: Rendering templates...")
        faq_page = self.faq_template.render(
            product_data=parsed_product,
            logic_blocks=logic_blocks,
            additional_data={"questions": questions_result}
        )
        
        product_page = self.product_template.render(
            product_data=parsed_product,
            logic_blocks=logic_blocks
        )
        
        comparison_page = self.comparison_template.render(
            product_data=parsed_product,
            logic_blocks=logic_blocks,
            additional_data={"comparison": comparison_result["comparison"]}
        )
        
        # Step 6: Prepare final outputs
        outputs = {
            "faq_page": faq_page,
            "product_page": product_page,
            "comparison_page": comparison_page
        }
        
        self.execution_state["outputs"] = outputs
        
        return {
            "status": "success",
            "outputs": outputs,
            "execution_summary": {
                "parsed_product": parsed_product["name"],
                "questions_generated": questions_result["total_count"],
                "logic_blocks_generated": len(logic_blocks),
                "pages_generated": 3
            }
        }
    
    def save_outputs(self, output_dir: str = "outputs") -> None:
        """
        Save all generated pages as JSON files.
        
        Args:
            output_dir: Directory to save output files
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        if "outputs" not in self.execution_state:
            raise ValueError("No outputs to save. Run execute_pipeline first.")
        
        outputs = self.execution_state["outputs"]
        
        # Save FAQ page
        faq_path = os.path.join(output_dir, "faq.json")
        with open(faq_path, "w", encoding="utf-8") as f:
            json.dump(outputs["faq_page"], f, indent=2, ensure_ascii=False)
        print(f"Saved: {faq_path}")
        
        # Save product page
        product_path = os.path.join(output_dir, "product_page.json")
        with open(product_path, "w", encoding="utf-8") as f:
            json.dump(outputs["product_page"], f, indent=2, ensure_ascii=False)
        print(f"Saved: {product_path}")
        
        # Save comparison page
        comparison_path = os.path.join(output_dir, "comparison_page.json")
        with open(comparison_path, "w", encoding="utf-8") as f:
            json.dump(outputs["comparison_page"], f, indent=2, ensure_ascii=False)
        print(f"Saved: {comparison_path}")

