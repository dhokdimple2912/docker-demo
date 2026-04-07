import streamlit as st
import requests


st.title("GenAI Demo App")

user_input= st.text_input("Enter text:")

if st.button("Process"):
    if user_input:
        response = requests.get("http://localhost:8000/process",params={"text":user_input})
        data = response.json( )
        st.success(f"Output: {data['output']}")
    else:
        st.warning("Please enter some text")