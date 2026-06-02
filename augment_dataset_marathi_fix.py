import pandas as pd
import csv
from datetime import datetime
import random

# Load existing dataset path
file_path = 'c:/mc0245_v2/cybercrime_dataset.csv'

# New MARATHI Threat Data
marathi_threats = [
    ("मला तुला मारायचं आहे", "threats_violence", "high"),
    ("मी तुला जिवंत सोडणार नाही", "threats_violence", "high"),
    ("तुझे तुकडे तुकडे करीन", "threats_violence", "high"),
    ("तुला संपवून टाकीन मी", "threats_violence", "high"),
    ("तुला धडा शिकवल्याशिवाय राहणार नाही", "threats_violence", "high"),
    ("तुला गाडून टाकीन", "threats_violence", "high"),
    ("Mala tula maraycha ahe", "threats_violence", "high"),
    ("Mi tula jivant sodnar nahi", "threats_violence", "high"),
    ("Tula dhada shikavlyashivay rahnar nahi", "threats_violence", "high"),
    ("Tujhe photos viral karel me", "sexual_violence", "high")
]

# Create synthetic rows
new_rows = []
for i in range(200): # Adding 200 more high-precision Marathi threats
    text, category, severity = random.choice(marathi_threats)
    
    # Add variations
    padding = random.choice(["", "!", " सावधान.", " लवकरच.", " ...", " (Threat)"])
    final_text = f"{text}{padding}"
    
    row_id = f"threat_mar_res_{i:04d}"
    timestamp = datetime.now().isoformat()
    word_count = len(final_text.split())
    char_count = len(final_text)
    
    new_rows.append({
        'id': row_id,
        'text': final_text,
        'category': category,
        'severity': severity,
        'is_cybercrime': True,
        'timestamp': timestamp,
        'word_count': word_count,
        'char_count': char_count,
        'contains_urls': False,
        'contains_money_terms': False,
        'contains_urgency': True,
        'threat_level': 10.0 if severity == "high" else 8.0
    })

# Append to CSV
with open(file_path, 'a', newline='', encoding='utf-8') as f:
    dict_writer = csv.DictWriter(f, fieldnames=new_rows[0].keys())
    dict_writer.writerows(new_rows)

print(f"Successfully added {len(new_rows)} high-precision Marathi threats to {file_path}")
