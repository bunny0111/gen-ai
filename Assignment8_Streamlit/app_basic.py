# Task 1: Basic Streamlit App
# Run with: streamlit run app_basic.py

import streamlit as st

# 1. Title
st.title("Welcome to Streamlit!")

# 2. Text input for the user's name
name = st.text_input("Enter your name:")

# 3. Greet the user when the button is clicked
if st.button("Greet Me"):
    st.write(f"Hello, {name}!")
