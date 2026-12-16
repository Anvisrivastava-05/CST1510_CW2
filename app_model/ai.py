import streamlit as st
from openai import OpenAI

MODEL = "openai/gpt-oss-120b"


def ask_ai(question, history=None, client=None):
    if client is None:
        api_key = st.secrets.get("AI_API_KEY")

        if not api_key:
            return None

        client = OpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1"
        )

    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Answer questions clearly."
        }
    ]

    if history:
        messages += history

    messages.append({
        "role": "user",
        "content": question
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    return response.choices[0].message.content