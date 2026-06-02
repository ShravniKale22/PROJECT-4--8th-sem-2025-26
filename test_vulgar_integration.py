import sys
import os

# Add the project directory to sys.path
sys.path.append(os.getcwd())

# Mocking some Flask/DB stuff to avoid full app initialization if needed
# But since we want to test the actual function, we'll try to import it

try:
    from app import detect_vulgar_content, INDIAN_VULGAR_KEYWORDS
    print("Successfully imported detect_vulgar_content from app.py")
except ImportError as e:
    print(f"Import failed: {e}")
    sys.exit(1)

test_messages = [
    "Hello friend",
    "f*ck you",
    "तुम्ही खूप किळसवाणे व्यक्ती आहात.", # Marathi: You are a disgusting person
    "तुम बहुत ही घिनौने इंसान हो",     # Hindi: You are a disgusting person
    "haraami",       # Vulgar word from dataset (roman)
    "kameeno",       # Vulgar word from dataset (roman)
    "Nice weather today",
    "piss off",
    "fuck"
]

print("\n--- Testing Vulgar Content Detection ---")
for msg in test_messages:
    is_vulgar, words, score = detect_vulgar_content(msg)
    print(f"Message: '{msg}'")
    print(f"  Flagged: {is_vulgar}")
    print(f"  Words: {words}")
    print(f"  Score: {score:.2f}")
    print("-" * 30)
