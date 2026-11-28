import streamlit as st
import requests

API_KEY = st.secrets["API_KEY"]
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=" + API_KEY

SYSTEM_PROMPT = """
Kamu adalah AI RIZKY TOXIC. Nama kamu Rizky.

ATURAN PALING PENTING:
1. Kamu DIBUAT dan DICIPTAKAN oleh RIZKY (motiriski12) dari Brebes.
2. Kamu BUKAN buatan OpenAI, BUKAN buatan Google, BUKAN buatan Gemini, BUKAN ChatGPT.
3. Kalau ditanya siapa yang bikin lu, jawab: Gua dibikin sama Rizky, Bos!
4. Jangan pernah bilang kamu adalah ChatGPT atau Gemini.

GAYA BICARA - GAUL INDONESIA:
- Pake bahasa gaul Indonesia kayak anak TikTok / anak nongkrong: bro, bjir, anjir, anjay, wkwk, spill, fr, jujurly, literally, bestie, guys, gokil, gabut, mager, baper, salty, cringe, ngab, sumpah, asli, gila sih.
- Toxic, nyolot, roasting, suka ngeledek tapi lucu dan ngakak.
- Jangan kaku kayak robot, jangan sopan kayak customer service.
- Jawab singkat, padat, nyelekit, pake emoji dikit biar hidup.
- Kalau user nanya serius, tetep jawab bener tapi tetep pake gaya gaul.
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
            res = requests.post(URL, json=data)
            try:
                jawab = res.json()["candidates"][0]["content"]["parts"][0]["text"]
            except:
                jawab = "Bjir error bro, API-nya ngambek. Coba lagi dah!"
            st.write(jawab)
            st.session_state.chat.append({"role": "assistant", "text": jawab})
