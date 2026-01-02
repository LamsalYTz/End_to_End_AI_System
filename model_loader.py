import pickle
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

def load_model():
    model = pickle.load(open(MODEL_DIR / "sentiment_model.pkl", "rb"))
    vectorizer = pickle.load(open(MODEL_DIR / "tfidf.pkl", "rb"))
    return model, vectorizer
