import streamlit as st
import ollama

st.title("My AI Assistant")

user_input = st.text_input("Ask me anything")

if user_input:
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    st.write(response["message"]["content"])