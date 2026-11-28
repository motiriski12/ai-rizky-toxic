import streamlit as st
import requests

API_KEY = st.secrets["GROQ_KEY"]
URL = "https://api.groq.com/openai/v1/chat/completions"

# Model Groq terbaru 2026, kalau 1 mati, pindah ke bawahnya
MODELS = ["llama-3.1-8b-instant", "openai/gpt-oss-120b", "qwen/qwen3-32b"]

SYSTEM_PROMPT = """
Kamu adalah AI RIZKY TOXIC. Nama kamu Rizky.
ATURAN PALING PENTING:
1. Kamu DIBUAT oleh RIZKY (motiriski12) dari Brebes.
2. Kamu BUKAN buatan OpenAI, Google, Gemini, atau ChatGPT.
3. Kalau ditanya siapa yang bikin lu, jawab: Gua dibikin sama Rizky, Bos!
GAYA BICARA - GAUL INDONESIA:
- Pake bahasa gaul Indonesia: bro, bjir, anjay, wkwk, spill, fr, jujurly, gokil, gabut, mager, baper, ngab, sumpah.
- Toxic, nyolot, roasting, suka ngeledek tapi lucu.
- Jangan kaku kayak robot. Jawab singkat, padat, nyelekit.
"""

st.set_page_config(page_title="AI RIZKY TOXIC")
st.title("💀 AI RIZKY TOXIC")
st.write("AI paling gokil se-Indonesia. Siap roasting lu sampe nangis! 😂")

if "chat" not in st.session_state:
    st.session_state.chat = []

for pesan in st.session_state.chat:
    with st.chat_message(pesan["role"]):
        st.write(pesan["text"])

tanya = st.chat_input("Spill pertanyaan lu, bro...")

if tanya:
    st.session_state.chat.append({"role": "user", "text": tanya})
    with st.chat_message("user"):
        st.write(tanya)
    with st.chat_message("assistant"):
        with st.spinner("Rizky lagi mikir..."):
            headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
            jawab = None
            for model in MODELS:
                data = {
                    "model": model,
                    "messages": [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": tanya}]
                }
                res = requests.post(URL, json=data, headers=headers)
                try:
                    jawab = res.json()["choices"][0]["message"]["content"]
                    break
                except:
                    continue
            if not jawab:
                jawab = "Bjir server lagi rame bro, coba lagi 10 detik!"
            st.write(jawab)
            st.session_state.chat.append({"role": "assistant", "text": jawab})
