#!/usr/bin/env python3
"""
Explainable AI Model for Vulgar Word Detection
This module implements an XAI model using LIME for interpretable vulgarity detection
"""

import pandas as pd
import numpy as np
import pickle
import os
import re
import string
import time
import json
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Core ML libraries
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

# Text preprocessing
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# XAI libraries
try:
    import lime
    from lime.lime_text import LimeTextExplainer
    LIME_AVAILABLE = True
except ImportError:
    LIME_AVAILABLE = False

class VulgarXAIModel:
    """Explainable AI model for vulgar word detection"""
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.label_encoder = None
        self.lime_explainer = None
        self.model_trained = False
        self.model_path = 'vulgar_xai_model.pkl'
        self.last_loaded_time = 0
        
        # Initialize NLTK
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)
            nltk.download('stopwords', quiet=True)
        
        self.stop_words = set(stopwords.words('english'))
        
    def preprocess_text(self, text):
        """Preprocess text for model consumption"""
        if not isinstance(text, str):
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but preserve some (for leetspeak etc)
        text = re.sub(r'[^\w\s]', '', text)
        
        return text

    def prepare_data(self):
        """Load and prepare datasets for training"""
        print("Loading datasets...")
        
        # 1. Load Vulgar Dataset
        try:
            vulgar_df = pd.read_csv('indian_vulgar_words_dataset.csv')
            # Combine script and roman columns
            vulgar_texts = vulgar_df['word_roman'].astype(str).tolist() + \
                          vulgar_df['word_script'].astype(str).tolist()
            
            # Add common regional insults not in the dataset
            vulgar_texts.extend([
                "ghinauna", "ghinaune", "ghinauni", "badtameez", "jahil", "neech", "kameena",
                "घिनौना", "घिनौने", "घिनौनी", "बदतमीज", "जाहिल", "नीच", "कमीना",
                "kilaswana", "kilaswane", "kilaswani", "ghanerda", "ghanerde", "nalayak",
                "किळसवाणा", "किळसवाणे", "किळसवाणी", "घाणेरडा", "घाणेरडे", "नालायक", "नीच"
            ])
            vulgar_labels = ['vulgar'] * len(vulgar_texts)
        except Exception as e:
            print(f"Error loading vulgar dataset: {e}")
            return None, None
            
        # 2. Load Safe Dataset (from cybercrime_dataset.csv)
        try:
            cyber_df = pd.read_csv('cybercrime_dataset.csv')
            safe_texts = cyber_df[cyber_df['category'] == 'safe']['text'].astype(str).tolist()
            # Add a large base of manual common safe phrases for better balance
            safe_texts.extend([
                "Hello, how are you?", "Good morning", "Good night",
                "Let's meet tomorrow", "Happy birthday!", "Thank you for the help",
                "The weather is great today", "I am going to work",
                "What's for dinner?", "I love this song", "Working on a project",
                "See you later", "Take care", "Nice to meet you",
                "Are you coming?", "I'm at home", "Great job!", "Well done",
                "Congratulations", "Yes please", "No thank you", "Maybe later",
                "I don't know", "Can you help me?", "Of course", "Sure",
                "Awesome", "Perfect", "I'm busy now", "Talk to you soon",
                "Peace", "Friend", "Brother", "Sister", "Family", "Home",
                "School", "Office", "Dinner", "Lunch", "Breakfast",
                "Music", "Movie", "Game", "Sport", "Book", "Reading",
                "Hello", "Hi", "Hey", "Hii", "Helloo", "Namaste", "Suprabhat",
                "Kasa ahes?", "Kashi ahes?", "Mi majet aahe", "Kuthye aahes?",
                "Jevla ka?", "Jevali ka?", "Kya kar rahe ho?", "Khana khaya?",
                "Kaise ho?", "Sab thik hai", "Namashkar", "Vanakkam"
            ])
            safe_labels = ['safe'] * len(safe_texts)
        except Exception as e:
            print(f"Error loading safe dataset: {e}")
            safe_texts = ["safe text placeholder"] * 10
            safe_labels = ['safe'] * 10

        # Combine
        X = vulgar_texts + safe_texts
        y = vulgar_labels + safe_labels
        
        df = pd.DataFrame({'text': X, 'label': y})
        df = df.sample(frac=1).reset_index(drop=True) # Shuffle
        
        return df

    def train(self, test_size=0.2):
        """Train the model using the prepared data"""
        df = self.prepare_data()
        if df is None:
            return False
            
        X_processed = [self.preprocess_text(t) for t in df['text']]
        y = df['label']
        
        # Vectorizer
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 3),
            max_features=5000,
            analyzer='char_wb' # Character n-grams within word boundaries are great for slang/dialects
        )
        X_vec = self.vectorizer.fit_transform(X_processed)
        
        # Label Encoder
        self.label_encoder = LabelEncoder()
        y_encoded = self.label_encoder.fit_transform(y)
        
        # Split
        X_train, X_test, y_train, y_test = train_test_split(
            X_vec, y_encoded, test_size=test_size, random_state=42, stratify=y_encoded
        )
        
        # Model
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        print("Training RandomForest model...")
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        print(f"Model trained with accuracy: {acc:.4f}")
        print(classification_report(y_test, y_pred, target_names=self.label_encoder.classes_))
        
        # Initialize XAI
        if LIME_AVAILABLE:
            self.lime_explainer = LimeTextExplainer(
                class_names=list(self.label_encoder.classes_),
                random_state=42
            )
            
        self.model_trained = True
        return True

    def save_model(self):
        """Save the model to disk"""
        if not self.model_trained:
            return False
            
        data = {
            'model': self.model,
            'vectorizer': self.vectorizer,
            'label_encoder': self.label_encoder,
            'trained_at': datetime.now().isoformat()
        }
        with open(self.model_path, 'wb') as f:
            pickle.dump(data, f)
        print(f"Model saved to {self.model_path}")
        return True

    def load_model(self, force=False):
        """Load the model from disk"""
        if not os.path.exists(self.model_path):
            return False
            
        mtime = os.path.getmtime(self.model_path)
        if not force and self.model_trained and self.last_loaded_time >= mtime:
            return True
            
        try:
            with open(self.model_path, 'rb') as f:
                data = pickle.load(f)
            self.model = data['model']
            self.vectorizer = data['vectorizer']
            self.label_encoder = data['label_encoder']
            self.model_trained = True
            self.last_loaded_time = mtime
            
            # Re-init LIME
            if LIME_AVAILABLE:
                self.lime_explainer = LimeTextExplainer(
                    class_names=list(self.label_encoder.classes_),
                    random_state=42
                )
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False

    def predict(self, text):
        """Predict if text is vulgar or safe"""
        if not self.model_trained:
            if not self.load_model():
                return None
        
        processed = self.preprocess_text(text)
        vec = self.vectorizer.transform([processed])
        
        pred = self.model.predict(vec)[0]
        proba = self.model.predict_proba(vec)[0]
        
        label = self.label_encoder.inverse_transform([pred])[0]
        confidence = proba[pred]
        
        # Explain with LIME
        explanation = None
        if LIME_AVAILABLE and self.lime_explainer:
            try:
                def predict_fn(texts):
                    p_texts = [self.preprocess_text(t) for t in texts]
                    v = self.vectorizer.transform(p_texts)
                    return self.model.predict_proba(v)
                
                exp = self.lime_explainer.explain_instance(text, predict_fn, num_features=5)
                explanation = exp.as_list()
            except:
                pass
                
        return {
            'label': label,
            'confidence': float(confidence),
            'is_vulgar': label == 'vulgar',
            'explanation': explanation
        }

if __name__ == "__main__":
    v_model = VulgarXAIModel()
    if v_model.train():
        v_model.save_model()
        # Test
        test_cases = ["You are a bad person", "Hope you have a nice day", "लुच्चा आहेस तू", "f u c k"]
        for t in test_cases:
            res = v_model.predict(t)
            print(f"Text: {t} -> Label: {res['label']} ({res['confidence']:.2f})")
