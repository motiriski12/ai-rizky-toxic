import streamlit as st
import requests

API_KEY = st.secrets["GROQ_KEY"]
URL = "https://api.groq.com/openai/v1/chat/completions"

st.title("TEST RIZKY")
tanya = st.chat_input("Coba ketik Iss...")
if tanya:
    res = requests.post(URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}, json={"model": "openai/gpt-oss-120b", "messages": [{"role": "user", "content": tanya}]}, timeout=30)
    st.write(res.json())
