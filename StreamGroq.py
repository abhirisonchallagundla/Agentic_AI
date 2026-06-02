import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="Groq AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("Groq AI Chatbot Application")
st.write("Chat with LLaMA using Groq API")

# Enter API key
api_key = st.text_input(
    "Enter your Groq API Key",
    type="password"
)

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message here...")

# Process chat
if user_input:

    # Check API key
    if not api_key:
        st.warning("Please enter your API key to continue.")
        st.stop()

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    try:
        # Create Groq client
        client = Groq(api_key=api_key)

        # Generate response
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages
        )

        ai_reply = response.choices[0].message.content

        # Display assistant response
        with st.chat_message("assistant"):
            st.markdown(ai_reply)

        # Save assistant response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": ai_reply
            }
        )

    except Exception as e:
        st.error(f"Error: {e}")