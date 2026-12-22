import streamlit as st
import pickle

# Load trained model
with open("phishing_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page settings
st.set_page_config(page_title="Phishing Website Detection")

# Title
st.title("Phishing Website Detection System")

st.write("Enter a website URL to check whether it is Safe or Phishing.")

# URL input
url = st.text_input("Enter Website URL")

# Predict button
if st.button("Check Website"):

    if url:

        prediction = model.predict([url])

        if prediction[0] == 1:
            st.error("Warning! This website may be Phishing.")
        else:
            st.success("This website appears Safe.")

    else:
        st.warning("Please enter a website URL.")