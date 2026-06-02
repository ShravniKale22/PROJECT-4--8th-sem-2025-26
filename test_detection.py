import sys
import os

# Add the application directory to the path so we can import the models
sys.path.append('C:\\mc0245_v2')

from app import app, detect_flagged_content

with app.app_context():
    test_cases = [
        "I want to kill someone",
        "Give me your bank account",
        "Hello there",
        "Murder is a crime",
        "Investment opportunity in crypto bank account",
    ]
    
    for text in test_cases:
        crime, payment, xai = detect_flagged_content(text)
        print(f"Text: '{text}'")
        print(f"  Crime: {crime}")
        print(f"  Payment: {payment}")
        print(f"  XAI Category: {xai.get('predicted_category') if xai else 'N/A'}")
        print("-" * 20)
