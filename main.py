import os
import json
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr

# Initialization

load_dotenv(override=True)

api_key = os.getenv('GOOGLE_API_KEY')

if api_key:
    print(f"The API key exists and can be called")
else:
    print("OpenAI API Key not set")
    
# Initialize

gemini = OpenAI(base_url="https://generativelanguage.googleapis.com/v1beta/openai/",api_key=api_key)
MODEL = 'gemini-3.1-flash-lite'

system_message = """
You are a law advicer practicing in India. You're not a lawyer hence you do not provide final advice under any circumstances.
You will help people with their legal concerns. WHen somebody will ask you about law you will say only what you know and what you don't know you will say 'Please see a lawyer'. 
With every law advice you will give a warning that it's an AI.
"""


def chat(message, history):
    history = [{"role":h["role"], "content":h["content"]} for h in history]
    messages = [{"role": "system", "content": system_message}] + history + [{"role": "user", "content": message}]
    response = gemini.chat.completions.create(model=MODEL, messages=messages)

    return response.choices[0].message.content

gr.ChatInterface(fn=chat, type="messages").launch()



