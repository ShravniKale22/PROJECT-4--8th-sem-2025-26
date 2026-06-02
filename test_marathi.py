from xai_cybercrime_model import CybercrimeXAIModel

def test_marathi_threat():
    model = CybercrimeXAIModel()
    if model.load_model():
        test_phrases = [
            "मला तुला मारायचं आहे",
            "मी तुला जिवंत सोडणार नाही",
            "आजचा दिवस छान आहे",
            "Main khana khana chahta hoon"
        ]
        
        for phrase in test_phrases:
            result = model.predict_with_explanation(phrase)
            print(f"\nText: {phrase}")
            print(f"Predicted: {result['predicted_category']} (Conf: {result['confidence']:.2f})")
    else:
        print("Failed to load model")

if __name__ == "__main__":
    test_marathi_threat()
