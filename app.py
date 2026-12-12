
import streamlit as st
import joblib

from feature import extract_feature

model = joblib.load("phishing_model.pkl")

st.title("Phishing Detection Website")
st.write("Check whether a website is Phishing or Legitimate.")

url = st.text_input("Enter Website URL")

if st.button("Check URL"):

    if url.strip() == "":
        st.warning("Please enter a URL")

    else:
        features = extract_feature(url)

        prediction = model.predict([features])[0]

        st.write("Model Prediction:", prediction)

        if prediction == "bad":
            st.error("Warning! This is a Phishing Website")

        elif prediction == "good":
            st.success("This is a Legitimate Website")

        else:
            st.warning("Unknown prediction label")
