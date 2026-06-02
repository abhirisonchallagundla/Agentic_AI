import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="ollama AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("ollama AI Chatbot Application")
st.write("Chat with LLaMA using ollama API")

# Enter API key


# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message here...")


   

if user_input:
    with st.chat_message("user"):
        st.markdown(user_input)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        stream = ollama.chat(
            model="llama3.2",
            messages=st.session_state.messages,
            stream=True
        )
        for chunk in stream:
            content=chunk["message"]["content"]
            full_response += content
            message_placeholder.markdown(full_response+"▌")
        message_placeholder.markdown(full_response)
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )