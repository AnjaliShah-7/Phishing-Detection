"""Web interface. Run with: streamlit run app.py"""
import joblib
import pandas as pd
import streamlit as st

from features import extract_features, is_valid_url

st.set_page_config(page_title="Phishing URL Detector", page_icon="🔍")


@st.cache_resource  # load the model once, not on every click
def load_model():
    return joblib.load("model.joblib")


st.title("🔍 Phishing URL Detector")
st.write("Paste a web address to check whether it looks like phishing.")

with st.form("check"):
    url = st.text_input("URL", placeholder="https://example.com/login")
    clicked = st.form_submit_button("Check URL", type="primary")

if clicked:
    if not is_valid_url(url):
        st.warning("Enter a valid URL, such as example.com/page")
    else:
        features = extract_features(url)
        # Probabilities are in the order [legitimate, phishing]
        probs = load_model().predict_proba(pd.DataFrame([features]))[0]
        if probs[1] >= 0.5:
            st.error(f"⚠️ Potentially Phishing. Confidence: {probs[1]:.0%}")
        else:
            st.success(f"✅ Legitimate. Confidence: {probs[0]:.0%}")
        st.caption("This is a model's estimate from the URL text only. "
                   "'Potentially Phishing' covers malicious URLs in general. "
                   "It is not a guarantee that a site is safe.")
        with st.expander("See the extracted features"):
            st.table(pd.Series(features, name="value"))
