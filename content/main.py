"""
Main entry point for the Multi-Agent Content Generation System.
Executes the complete pipeline and generates all output files.
"""

import json
from orchestrator import Orchestrator


def main():
    """
    Main execution function.
    Loads input data, runs the pipeline, and generates outputs.
    """
    # Input product data (the only source of truth)
    raw_product_data = {
        "product_name": "GlowBoost Vitamin C Serum",
        "concentration": "10% Vitamin C",
        "skin_type": ["Oily", "Combination"],
        "key_ingredients": ["Vitamin C", "Hyaluronic Acid"],
        "benefits": ["Brightening", "Fades dark spots"],
        "how_to_use": "Apply 2–3 drops in the morning before sunscreen",
        "side_effects": "Mild tingling for sensitive skin",
        "price": "₹699"
    }
    
    print("=" * 60)
    print("Multi-Agent Content Generation System")
    print("=" * 60)
    print()
    
    # Initialize orchestrator
    orchestrator = Orchestrator()
    
    # Execute pipeline
    try:
        result = orchestrator.execute_pipeline(raw_product_data)
        
        print()
        print("=" * 60)
        print("Pipeline Execution Summary")
        print("=" * 60)
        print(f"Status: {result['status']}")
        print(f"Product: {result['execution_summary']['parsed_product']}")
        print(f"Questions Generated: {result['execution_summary']['questions_generated']}")
        print(f"Logic Blocks Generated: {result['execution_summary']['logic_blocks_generated']}")
        print(f"Pages Generated: {result['execution_summary']['pages_generated']}")
        print()
        
        # Save outputs
        print("Saving output files...")
        orchestrator.save_outputs()
        
        print()
        print("=" * 60)
        print("Pipeline execution completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"Error during pipeline execution: {str(e)}")
        raise


if __name__ == "__main__":
    main()

