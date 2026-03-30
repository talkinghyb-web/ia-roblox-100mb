import gradio as gr
import requests
import os

# Esta función conecta con el modelo SmolLM de 100MB
def chat(message, history):
    # Usamos la API gratuita de Hugging Face para no pagar servidor
    api_url = "https://api-inference.huggingface.co"
    headers = {"Authorization": f"Bearer {os.getenv('HF_TOKEN')}"}
    payload = {"inputs": message}
    
    response = requests.post(api_url, headers=headers, json=payload)
    return response.json()[0]['generated_text']

gr.ChatInterface(chat).launch()
