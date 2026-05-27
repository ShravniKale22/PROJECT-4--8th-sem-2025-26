# PROJECT-4--8th-sem-2025-26 (Final year project)
CYBERBULLYING DETECTION SYSTEM FROM SOCIAL MEDIA PLATFORM

This was my final year major project in which I served as the Team Leader for the final year project, managing project development, coordinating team activities, and overseeing the successful implementation of the project

Our proposed system begins with the design of a Flask-based social media platform, which enables users to create posts, interact with others, and report offensive content. 
For the detection modules, labeled text datasets are collected to train cyberbullying classifiers, while NSFW image datasets are used for inappropriate content recognition. Preprocessing is applied to the data, including tokenization, stopword removal, and lemmatization for text, along with image normalization and resizing for TensorFlow models. 
The model training phase involves building machine learning classifiers such as Logistic Regression, or BERT for text-based cyberbullying detection, alongside CNN-based TensorFlow models for NSFW image detection. To enhance robustness, a keyword filtering mechanism is incorporated, instantly blocking abusive language from being posted. 
The trained models are then integrated into the Flask framework via APIs, with Flask-Login and Bcrypt ensuring secure authentication and password encryption. Finally, the system is deployed with SQLite and SQLAlchemy to manage user data and content, supported by an admin panel and real-time alert notifications, ensuring a comprehensive and secure cyberbullying detection platform.
To improve transparency and trust in the prediction process, the project also implements Explainable Artificial Intelligence (XAI) techniques using SHAP and LIME. These tools help explain how the machine learning model makes decisions by highlighting the words or features that influenced the prediction. This makes the system more understandable, reliable, and easier to analyze.
