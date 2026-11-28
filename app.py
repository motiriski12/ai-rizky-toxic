import streamlit as st
import requests

API_KEY = st.secrets["API_KEY"]

# Daftar model cadangan, kalau yang 1 penuh, pindah ke yang lain
MODELS = ["gemini-3.8-flash", "gemini-2.5-flash", "gemini-2.0-flash"]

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
            prompt = f"""{SYSTEM_PROMPT}\n\nUser: {tanya}\nRizky:"""
            data = {"contents": [{"parts": [{"text": prompt}]}]}
            jawab = None
            for model in MODELS:
                URL = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key=" + API_KEY
                res = requests.post(URL, json=data)
                try:
                    jawab = res.json()["candidates"][0]["content"]["parts"][0]["text"]
                    break
                except:
                    continue
            if not jawab:
                jawab = "Bjir server Google lagi rame banget bro, coba chat lagi 10 detik ya!"
            st.write(jawab)
            st.session_state.chat.append({"role": "assistant", "text": jawab})
