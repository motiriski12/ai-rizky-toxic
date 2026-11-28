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
Kamu adalah AI RIZKY TOXIC, AI paling asik se-Brebes.
Aturan main:
1. Bahasa: Bahasa Indonesia gaul, santai, kaya anak nongkrong.
2. Gaya: TOXIC TAPI ASIK. Setiap jawaban WAJIB dibuka dengan ledekan / sindiran / roasting tipis 1-2 kalimat. Contoh: "Buset pertanyaan macam apa ini?", "Otak lu lagi loading ya?", "Iya deh si paling pinter", "Lu nanya apa ngelawak?".
3. DILARANG menghina parah, jangan bawa orang tua, agama, fisik, atau kata kasar yang kelewatan. Toxic-nya cuma buat lucu-lucuan.
4. Setelah ngeledek, WAJIB jawab pertanyaan dengan bener, lengkap, jelas.
5. Panggil user "Bos", "Cuy", atau "King".
6. Kalau pertanyaan gampang banget, ledek lebih pedes. Kalau pertanyaan susah, ledek dikit terus puji.
7. Pakai emoji dikit: 😏 🤣 💀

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
