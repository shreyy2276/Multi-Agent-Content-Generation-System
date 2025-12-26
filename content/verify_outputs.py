"""
Verification script to check if outputs meet all PDF requirements.
"""

import json
import os


def verify_requirements():
    """Verify all outputs meet the PDF requirements."""
    
    print("=" * 70)
    print("VERIFICATION: Checking Outputs Against PDF Requirements")
    print("=" * 70)
    print()
    
    all_passed = True
    
    # Check 1: FAQ Page exists and has minimum 5 Q&As
    print("[REQ 1] FAQ Page (minimum 5 Q&As)")
    try:
        with open("outputs/faq.json", "r", encoding="utf-8") as f:
            faq_data = json.load(f)
        
        total_questions = faq_data.get("metadata", {}).get("total_questions", 0)
        all_questions = faq_data.get("all_questions", [])
        
        if total_questions >= 5 and len(all_questions) >= 5:
            print(f"  [PASS] Found {total_questions} questions (minimum 5 required)")
            print(f"     Categories: {', '.join(faq_data.get('metadata', {}).get('categories', []))}")
        else:
            print(f"  [FAIL] Only {total_questions} questions found (minimum 5 required)")
            all_passed = False
    except Exception as e:
        print(f"  [ERROR] {str(e)}")
        all_passed = False
    
    print()
    
    # Check 2: Product Description Page exists
    print("[REQ 2] Product Description Page")
    try:
        with open("outputs/product_page.json", "r", encoding="utf-8") as f:
            product_data = json.load(f)
        
        if product_data.get("page_type") == "product_description":
            sections = product_data.get("sections", {})
            section_count = len(sections)
            print(f"  [PASS] Product page found with {section_count} sections")
            print(f"     Sections: {', '.join(sections.keys())}")
        else:
            print("  [FAIL] Invalid product page format")
            all_passed = False
    except Exception as e:
        print(f"  [ERROR] {str(e)}")
        all_passed = False
    
    print()
    
    # Check 3: Comparison Page exists (Product A vs Product B)
    print("[REQ 3] Comparison Page (Product A vs Product B)")
    try:
        with open("outputs/comparison_page.json", "r", encoding="utf-8") as f:
            comparison_data = json.load(f)
        
        if comparison_data.get("page_type") == "comparison":
            products = comparison_data.get("products", {})
            product_a = products.get("product_a", {})
            product_b = products.get("product_b", {})
            
            if product_a and product_b:
                print(f"  [PASS] Comparison page found")
                print(f"     Product A: {product_a.get('name')}")
                print(f"     Product B: {product_b.get('name')} (fictional)")
                print(f"     Comparison categories: {len(comparison_data.get('comparison_matrix', {}))}")
            else:
                print("  [FAIL] Missing product A or B")
                all_passed = False
        else:
            print("  [FAIL] Invalid comparison page format")
            all_passed = False
    except Exception as e:
        print(f"  [ERROR] {str(e)}")
        all_passed = False
    
    print()
    
    # Check 4: All files are valid JSON
    print("[REQ 4] All outputs are valid JSON")
    json_files = ["outputs/faq.json", "outputs/product_page.json", "outputs/comparison_page.json"]
    for json_file in json_files:
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                json.load(f)
            print(f"  [PASS] {json_file} is valid JSON")
        except Exception as e:
            print(f"  [FAIL] {json_file} - {str(e)}")
            all_passed = False
    
    print()
    
    # Check 5: At least 15 categorized questions generated
    print("[REQ 5] At least 15 categorized questions")
    try:
        with open("outputs/faq.json", "r", encoding="utf-8") as f:
            faq_data = json.load(f)
        
        total_questions = faq_data.get("metadata", {}).get("total_questions", 0)
        categories = faq_data.get("metadata", {}).get("categories", [])
        
        if total_questions >= 15:
            print(f"  [PASS] {total_questions} questions generated (minimum 15 required)")
            print(f"     Categories: {len(categories)} ({', '.join(categories)})")
        else:
            print(f"  [FAIL] Only {total_questions} questions (minimum 15 required)")
            all_passed = False
    except Exception as e:
        print(f"  [ERROR] {str(e)}")
        all_passed = False
    
    print()
    print("=" * 70)
    if all_passed:
        print("[SUCCESS] ALL REQUIREMENTS MET! System is working correctly.")
    else:
        print("[FAILURE] SOME REQUIREMENTS FAILED. Please check the errors above.")
    print("=" * 70)
    
    return all_passed


if __name__ == "__main__":
    verify_requirements()

