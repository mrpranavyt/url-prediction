import streamlit as st
import joblib
from feature_extraction import extract_features

# Load trained model
model = joblib.load("url_model.pkl")

# Page configuration
st.set_page_config(
    page_title="AI URL Safety Checker",
    page_icon="🔐",
    layout="centered"
)

# Custom CSS for professional UI
st.markdown("""
<style>
/* Main background */
.main {
    background-color: #0e1117;
}

/* Hide default Streamlit label space */
div[data-testid="stTextInput"] > label {
    display: none;
}

/* Title styling */
.title {
    text-align: center;
    font-size: 42px;
    font-weight: 700;
    color: #e5e7eb;
    margin-bottom: 5px;
}

/* Subtitle styling */
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #9ca3af;
    margin-bottom: 35px;
}

/* Card container */
.card {
    background-color: #111827;
    padding: 28px;
    border-radius: 16px;
    box-shadow: 0px 10px 25px rgba(0,0,0,0.45);
}

/* Footer */
.footer {
    text-align: center;
    color: #9ca3af;
    margin-top: 40px;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# Title section
st.markdown('<div class="title">🔐 AI URL Safety Checker</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Detect Safe and Malicious URLs using Machine Learning</div>',
    unsafe_allow_html=True
)

# Main card UI
st.markdown('<div class="card">', unsafe_allow_html=True)

url = st.text_input(
    "",
    placeholder="https://www.example.com"
)

if st.button("🔍 Analyze URL"):
    if url.strip() == "":
        st.warning("⚠️ Please enter a valid URL")
    else:
        features = extract_features(url)
        prediction = model.predict([features])[0]

        if prediction == 0:
            st.success("✅ **This URL is SAFE**\n\nNo suspicious patterns detected.")
        else:
            st.error("🚨 **This URL is UNSAFE**\n\nPotential phishing or malicious activity detected.")

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown(
    '<div class="footer">© 2025 | AI-Based URL Classification Project</div>',
    unsafe_allow_html=True
)
