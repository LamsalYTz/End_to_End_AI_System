# 🚀 End-to-End AI Sentiment Analysis System

A production-ready AI system that analyzes text sentiment using Machine Learning and serves predictions via API and UI.

## 🔥 Features
- TF-IDF + SVM sentiment classification
- FastAPI REST API for model serving
- Dockerized deployment
- Streamlit frontend
- Confidence score with predictions
- Modular & scalable architecture

## 🧠 System Architecture
User → Streamlit UI → FastAPI → ML Model → JSON Response

## 🛠 Tech Stack
- Python
- Scikit-learn
- FastAPI
- Docker
- Streamlit
- NLP (TF-IDF)

## ▶️ How to Run

### 1. Build Docker Image
```bash
docker build -t ai-sentiment-api .
