import streamlit as st
import pandas as pd

from app_model.ai import ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records

st.set_page_config(page_title="Ask AI", layout="wide")

st.title("Ask AI")
st.write("Ask questions about the earthquake dataset.")
if "chat" not in st.session_state:
    st.session_state["chat"] = []

for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question")

if question:
    with st.chat_message("user"):
        st.write(question)

    with st.spinner("Thinking..."):
        reply = ask_ai(question, st.session_state["chat"])

    if reply:
        with st.chat_message("assistant"):
            st.write(reply)

        st.session_state["chat"] += [
            {"role": "user", "content": question},
            {"role": "assistant", "content": reply}
        ]
    else:
        st.warning("AI is unavailable. Please check your API key.")