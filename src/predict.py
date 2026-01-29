import pickle
from src.preprocessing import preprocess_text

class SpamPredictor:
    def __init__(self, models_path: str):
        with open(f"{models_path}/spam_model.pkl", "rb") as f:
            self.model = pickle.load(f)

        with open(f"{models_path}/tfidf_vectorizer.pkl", "rb") as f:
            self.tfidf = pickle.load(f)

        with open(f"{models_path}/model_metrics.pkl", "rb") as f:
            self.metrics = pickle.load(f)

    def predict(self, text: str) -> dict:
        clean_text = preprocess_text(text)

        if not clean_text:
            return {
                "label": "EMPTY",
                "is_spam": False,
                "confidence": 0.0
            }

        X = self.tfidf.transform([clean_text])
        prob = float(self.model.predict_proba(X)[0][1])

        threshold = self.metrics["threshold"]
        is_spam = prob >= threshold

        return {
            "message": text,
            "clean_message": clean_text,
            "confidence": prob,
            "is_spam": is_spam,
            "label": "SPAM" if is_spam else "HAM"
        }
