import gradio as gr
from groq import Groq

client = Groq(api_key=" ")

def chatbot(message, history):
    messages = []

    # Convert history to Groq format
    for user, bot in history:
        messages.append({"role": "user", "content": user})
        messages.append({"role": "assistant", "content": bot})

    messages.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=messages
    )

    # ✅ RETURN ONLY STRING
    return response.choices[0].message.content

# Launch UI
gr.ChatInterface(fn=chatbot).launch(share=False)