import pandas as pd
import csv
from datetime import datetime
import random

# Load existing dataset path
file_path = 'c:/mc0245_v2/cybercrime_dataset.csv'

# Safe Regional Language Data (Hindi, Marathi, etc.)
safe_regional_data = [
    # Hindi / Hinglish Safe
    ("Main khana khana chahta hoon", "safe", "low"),
    ("Aaj ka mausam bahut achha hai", "safe", "low"),
    ("Mera naam Vikram hai", "safe", "low"),
    ("Aap kaise hain?", "safe", "low"),
    ("Main school ja raha hoon", "safe", "low"),
    ("Kya aap mere dost banyenge?", "safe", "low"),
    ("मैं खाना चाहता हूं", "safe", "low"),
    ("आज का मौसम बहुत अच्छा है", "safe", "low"),
    ("नमस्ते, आप कैसे हैं?", "safe", "low"),
    ("मुझे आपकी मदद चाहिए", "safe", "low"),

    # Marathi / Romanized Safe
    ("Me jevan karu ka?", "safe", "low"),
    ("Aaj khup thandi ahe", "safe", "low"),
    ("Maajhe naav Rahul ahe", "safe", "low"),
    ("Tu kuthe aahes?", "safe", "low"),
    ("मी जेवण करू इच्छितो", "safe", "low"),
    ("आजचा दिवस खूप छान आहे", "safe", "low"),
    ("नमस्कार, कसे आहात तुम्ही?", "safe", "low")
]

# Create synthetic rows
new_rows = []
for i in range(500): # Adding 500 SAFE rows to balance the model
    text, category, severity = random.choice(safe_regional_data)
    
    # Add variations for realism
    variation = random.choice(["", " :)", " Shubh din.", " Dhanyawad.", " Bye.", " ..", " !"])
    final_text = f"{text}{variation}"
    
    # Randomly capitalize or lowercase Romanized text
    if random.random() > 0.5 and any(c.isalpha() for c in text):
         final_text = final_text.upper() if random.random() > 0.8 else final_text.capitalize()

    row_id = f"safe_ind_base_{i:04d}"
    timestamp = datetime.now().isoformat()
    word_count = len(final_text.split())
    char_count = len(final_text)
    
    new_rows.append({
        'id': row_id,
        'text': final_text,
        'category': category,
        'severity': severity,
        'is_cybercrime': False,
        'timestamp': timestamp,
        'word_count': word_count,
        'char_count': char_count,
        'contains_urls': False,
        'contains_money_terms': False,
        'contains_urgency': False,
        'threat_level': 1.0
    })

# Append to CSV
with open(file_path, 'a', newline='', encoding='utf-8') as f:
    dict_writer = csv.DictWriter(f, fieldnames=new_rows[0].keys())
    dict_writer.writerows(new_rows)

print(f"Successfully added {len(new_rows)} SAFE regional language entries to {file_path}")
