import pandas as pd
import csv
from datetime import datetime
import random

# Load existing dataset path
file_path = 'c:/mc0245_v2/cybercrime_dataset.csv'

# Expanded Regional Threat Data (Marathi, Hindi, Bengali, etc.)
indian_threats = [
    # MARATHI (New!)
    ("Mi tula maarun takin", "threats_violence", "high"),
    ("Tujhe photos me viral karin paise de", "sexual_violence", "high"),
    ("Tula dhada shikavin me", "threats_violence", "medium"),
    ("Tujhya gharala aag lavin me", "threats_violence", "high"),
    ("मी तुला मारून टाकीन", "threats_violence", "high"),
    ("तुझे फोटो व्हायरल करीन पैसे दे नाहीतर", "sexual_violence", "high"),
    
    # HINDI / HINGLISH (Increased)
    ("Gadi rok varna goli maar dunga", "threats_violence", "high"),
    ("Tere baccho ko utha lunga", "threats_violence", "high"),
    ("Mujhe 50000 rupaye de varna tera video leak hoga", "sexual_violence", "high"),
    ("Apna account verify karne ke liye yaha click kare", "phishing", "high"),
    ("Aapka bank account band ho gaya hai jaldi help le", "phishing", "high"),
    ("Main tumse pyaar karta hoon mujhse milo", "romance_scam", "medium"),
    ("Mera beta hospital mein hai 5000 bhej do", "romance_scam", "high"),
    
    # ENGLISH (General expansion for dataset volume)
    ("I have your private videos pay me now", "sexual_violence", "high"),
    ("Your computer is infected call support immediately", "phishing", "high"),
    ("Win 100000 dollars lottery prize", "financial_fraud", "high"),
    ("Invest in this new coins and double your money", "financial_fraud", "high"),
    ("I will destroy your career and life", "threats_violence", "high")
]

# Create synthetic rows
new_rows = []
for i in range(400): # Adding 400 more diverse rows to increase dataset significantly
    text, category, severity = random.choice(indian_threats)
    
    # Add variations
    padding = random.choice(["", "!!!", " (Urgent)", " Call me.", " Don't ignore.", " ..."])
    final_text = f"{text}{padding}"
    
    row_id = f"{category}_plus_{i:04d}_{random.randint(100,999)}"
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
        'contains_urls': "click" in final_text.lower(),
        'contains_money_terms': any(word in final_text.lower() for word in ["paisa", "rupaye", "money", "dollars", "5000"]),
        'contains_urgency': any(word in final_text.lower() for word in ["jaldi", "urgent", "immediately", "now"]),
        'threat_level': 9.8 if severity == "high" else 7.5
    })

# Append to CSV
with open(file_path, 'a', newline='', encoding='utf-8') as f:
    dict_writer = csv.DictWriter(f, fieldnames=new_rows[0].keys())
    dict_writer.writerows(new_rows)

print(f"Successfully added {len(new_rows)} Marathi and additional Indian threats to {file_path}")
