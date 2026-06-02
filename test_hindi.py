from xai_cybercrime_model import CybercrimeXAIModel

def test_hindi_safe():
    model = CybercrimeXAIModel()
    if model.load_model():
        test_phrases = [
            "मैं खाना चाहता हूं",
            "आज का मौसम अच्छा है",
            "मैं तुम्हें मार दूँगा",
            "Main khana khana chahta hoon"
        ]
        
        for phrase in test_phrases:
            result = model.predict_with_explanation(phrase)
            print(f"\nText: {phrase}")
            print(f"Predicted: {result['predicted_category']} (Conf: {result['confidence']:.2f})")
    else:
        print("Failed to load model")

if __name__ == "__main__":
    test_hindi_safe()
