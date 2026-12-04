import streamlit as st
import joblib
import os

# Get the current project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load trained model files
model = joblib.load(os.path.join(BASE_DIR, "phishing_model.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "vectorizer.pkl"))
# Page settings
st.set_page_config(
    page_title="Phishing Email Detector",
    page_icon="🛡️",
    layout="centered"
)

# Application heading
st.title("🛡️ Phishing Email Detection System")

st.write(
    "A Machine Learning application that identifies "
    "potentially phishing emails."
)

st.divider()

# Email input
email = st.text_area(
    "Enter Email Content",
    placeholder="Paste your email content here...",
    height=200
)

# Analyze button
if st.button("Analyze Email", use_container_width=True):

    if email.strip():

        # Transform email
        email_vector = vectorizer.transform([email])

        # Predict
        prediction = model.predict(email_vector)[0]

        # Get prediction probabilities
        probabilities = model.predict_proba(email_vector)[0]

        confidence = max(probabilities) * 100

        st.subheader("Analysis Result")

        if prediction == "Phishing Email":
            st.error("⚠️ Potential Phishing Email Detected!")

        else:
            st.success("✅ Classified as Safe Email")

        st.metric("Model Confidence", f"{confidence:.2f}%")

    else:
        st.warning("Please enter email content.")

st.divider()

st.caption(
    "Developed using Python, TF-IDF and Logistic Regression."
)

st.caption(
    "Educational demonstration. Always verify suspicious emails independently."
)
