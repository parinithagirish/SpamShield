import streamlit as st
import joblib
import re
import string

st.set_page_config(page_title="SpamShield", page_icon="🛡️")

model = joblib.load("spam_model.pkl")

def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'\d+', '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = re.sub(r'\s+', ' ', text).strip()
    return text

st.title("🛡️ SpamShield")
st.subheader("AI-Powered SMS Spam Detection")

message = st.text_area("Enter your SMS message:")

if st.button("Check Message"):
    if message.strip():
        cleaned = clean_text(message)
        prediction = model.predict([cleaned])[0]

        if prediction == 1:
            st.error("🚨 SPAM MESSAGE DETECTED!")
        else:
            st.success("✅ SAFE MESSAGE")
    else:
        st.warning("Please enter a message.")
