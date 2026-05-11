import pandas as pd
from src.processor import load_and_merge
from src.rules import check_denial_rules
from src.analyzer import DenialAnalyzer

def main():
    print("🚀 Starting Gabeo RCM Hybrid Intelligence System...")
    
    # 1. Prepare Data
    try:
        df = load_and_merge()
    except FileNotFoundError:
        print("❌ Error: Run 'python scripts/generate_data.py' first!")
        return

    # 2. Initialize AI
    ai = DenialAnalyzer()
    
    print(f"--- Analyzing {len(df)} Claims ---\n")
    
    # 3. Process each claim
    for i, row in df.iterrows():
        print(f"Claim ID: {row['ec_ClaimNo']}")
        
        # Check Hard Rules First
        is_recoverable, message = check_denial_rules(row)
        
        if not is_recoverable:
            print(f"Result: {message}")
        else:
            # If rules pass, use AI for deep reasoning
            print("Status: Complex Denial. Invoking Local AI...")
            insight = ai.get_ai_insight(row)
            print(f"AI Insight: {insight}")
            
        print("-" * 50)

if __name__ == "__main__":
    main()