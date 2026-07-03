import streamlit as st

#Take a user input\
st.title("Take the Input")
name= st.text_input("Enter your name")

if st.button("Submit"):
  st.write(f"print the name: {name}")
