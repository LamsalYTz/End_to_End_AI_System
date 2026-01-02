import streamlit as st
import requests

st.set_page_config(page_title="AI Sentiment", layout="centered")

st.title("🧠 AI Review Intelligence System")
st.write("Analyze the Sentiment Using AI")

user_input = st.text_area("Enter Your Review")

if st.button("Analyze"):
    if user_input.strip() == " ":
        st.warning("Please Enter Some text.")
    else:
        res = requests.post(
            "https://localhost:8000/predict",
            json={"text": user_input}
        )

        if res.status_code == 200:
            results = res.json()
            st.success(f"Sentiment: {results['sentiment'].upper()}")
            st.info(f"Confidence: {results['confidence']}")
        else:
            st.error("API Error Please Try Again!")
            