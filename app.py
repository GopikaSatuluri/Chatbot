import gradio as gr
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def chatbot(message, history):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=message
    )

    return response.text

demo = gr.ChatInterface(
    fn=chatbot,
    title="My AI Chatbot",
    description="Ask me anything!"
)

demo.launch()