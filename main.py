from fastapi import FastAPI
from app.model_loader import load_model
from app.preprocessor import clean_text
from app.schema import ReviewRequest
from fastapi import HTTPException
from app.logger import logger

app = FastAPI(title="AI Review Intelligence API")

model, vectorizer = load_model()

@app.post("/predict")
def predict_sentiment(review: ReviewRequest):
    if not review.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        cleaned = clean_text(review.text)
        vector = vectorizer.transform([cleaned])

        prediction = model.predict(vector)[0]
        confidence = model.predict_proba(vector).max()

        return {
        "sentiment": "positive" if prediction == 1 else "negative",
        "confidence" : round(float(confidence), 3)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

logger.info("Prediction request received")
