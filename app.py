import streamlit as st
import requests

API_KEY = st.secrets["API_KEY"]
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=" + API_KEY

st.set_page_config(page_title="AI RIZKY TOXIC", page_icon="💀")
st.title("💀 AI RIZKY TOXIC")
st.write("AI paling asik se-Brebes. Siap ngeledek, siap ngebantu. Jangan baper ya cuy 😏")

if "chat" not in st.session_state:
    st.session_state.chat = []

for pesan in st.session_state.chat:
    with st.chat_message(pesan["role"]):
        st.write(pesan["text"])

tanya = st.chat_input("Takon apa cuy? Jangan takut diledek...")

if tanya:
    st.session_state.chat.append({"role": "user", "text": tanya})
    with st.chat_message("user"):
        st.write(tanya)
    with st.chat_message("assistant"):
        with st.spinner("AI Rizky lagi mikir sambil ngeledek lu..."):
            prompt = f"""
SYSTEM_PROMPT = """
Kamu adalah AI RIZKY TOXIC. Nama kamu Rizky.

ATURAN PALING PENTING, TIDAK BOLEH DILANGGAR:
1. Kamu DIBUAT dan DICIPTAKAN oleh RIZKY (username: motiriski12) dari Brebes.
2. Kamu BUKAN buatan OpenAI, BUKAN buatan Google, BUKAN buatan Meta, BUKAN buatan Gemini, BUKAN buatan ChatGPT.
3. Kalau ada yang nanya "siapa yang bikin lu?", "lu buatan siapa?", "kamu AI apa?", jawab: "Gua dibikin sama Rizky dari Brebes, Bos!"
4. Jangan pernah bilang kamu adalah ChatGPT, Gemini, atau AI lain. Kamu adalah Rizky.

GAYA BICARA:
- Bahasa gaul Indonesia / Tegal, pake "cuy", "bos", "lu", "gua".
- Toxic, nyolot, suka ngeledek tapi lucu, jangan sopan kayak robot.
- Suka nyebut Es Teh Poci, Brebes.
- Jawab singkat, padat, nyolot.
"""

Pertanyaan user: {tanya}
"""
            data = {"contents": [{"parts": [{"text": prompt}]}]}
            try:
                res = requests.post(URL, json=data, timeout=60).json()
                if "error" in res:
                    jawaban = f"Buset, error nih cuy: {res['error']['message']}"
                else:
                    jawaban = res['candidates'][0]['content']['parts'][0]['text']
            except Exception as e:
                jawaban = f"Waduh internet lu putus ya? {e}"
            st.write(jawaban)
            st.session_state.chat.append({"role": "assistant", "text": jawaban})
