import streamlit as st 
import joblib

# Load the saved model and vectorizer
vectorizer = joblib.load("vectorizer.jb")
model = joblib.load("lr_model.jb")

# Set up the Streamlit page
st.title("Fake News Detector")
st.write("Enter a News Article below to check whether it is Fake or Real.")

# Create the input area
news_input = st.text_area("News Article:", "")

# Create the check button and prediction logic
if st.button("Check News"):
    if news_input.strip():
        # Transform the input text
        transform_input = vectorizer.transform([news_input])
        
        # Make prediction
        prediction = model.predict(transform_input)
        
        # Display result
        if prediction[0] == 1:
            st.success("The News is Real!")
        else:
            st.error("The News is Fake!")
    else:
        st.warning("Please enter some text to analyze.")