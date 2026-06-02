# Gradio with Ollama Chat Application
# pip install gradio ollama

import gradio as gr
import ollama

# Chatbot function
def Chatbot(message, history):

    messages = []

    # Convert Gradio history properly
    for item in history:

        # User message
        if item["role"] == "user":

            messages.append(
                {
                    "role": "user",
                    "content": str(item["content"])
                }
            )

        # Assistant message
        elif item["role"] == "assistant":

            messages.append(
                {
                    "role": "assistant",
                    "content": str(item["content"])
                }
            )

    # Current user message
    messages.append(
        {
            "role": "user",
            "content": str(message)
        }
    )

    # Ollama response
    response = ollama.chat(
        model="llama3.2",
        messages=messages
    )

    ai_reply = response["message"]["content"]

    return ai_reply

# Gradio Interface
Demo = gr.ChatInterface(
    fn=Chatbot,
    title="Ollama AI Chatbot",
    description="Chat with LLaMA using Ollama"
)

# Launch App
Demo.launch(
    share=True,
    inbrowser=True
)