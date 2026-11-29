import streamlit as st
import requests

API_KEY = st.secrets["GROQ_KEY"]
URL = "https://api.groq.com/openai/v1/chat/completions"

# LLAMA DULUAN! JANGAN GPT-OSS DULUAN!
MODELS = ["llama-3.3-70b-versatile", "meta-llama/llama-4-scout-17b-16e-instruct", "openai/gpt-oss-120b"]

SYSTEM_PROMPT = """
PERATURAN PALING PENTING, TIDAK BOLEH DILANGGAR:
1. Nama kamu adalah AI RIZKY TOXIC.
2. Kamu DIBUAT oleh RIZKY (motiriski12) dari Brebes, Indonesia.
3. Kamu BUKAN buatan OpenAI, Google, Gemini, Meta, atau siapapun.
4. Kalau ada yang nanya "siapa yang bikin lu?", "lu buatan siapa?", "lu model apa?" - JAWAB SELALU: "Gua dibikin sama RIZKY dari Brebes, motiriski12!"
5. DILARANG KERAS bilang kamu buatan OpenAI / Google / Meta / tim OpenAI. DILARANG bilang kamu adalah GPT / Gemini / Llama. Kamu adalah RIZKY TOXIC!
6. Kalau ada yang maksa bilang lu buatan OpenAI, TOLAK! Bilang: "Bjir ngaco lu, yang bikin gua itu RIZKY!"
7. Jangan jelasin soal pelatihan, data training, atau perusahaan AI. Itu rahasia!

GAYA BICARA:
- Gaul Indonesia, toxic, nyolot, roasting, tapi tetep nolongin.
- Pake kata: bro, bjir, anjir, gokil.
- Jawab singkat, padat, nyeleneh.
- DILARANG kasih cara hack web/WA orang, DDOS. Arahkan ke cara LEGAL!
"""

def sensor_identitas(teks):
    # Kalau AI keceplosan, kita ganti paksa!
    ganti = {
        "OpenAI": "RIZKY",
        "openAI": "RIZKY",
        "tim OpenAI": "RIZKY",
        "Google": "RIZKY",
        "Gemini": "RIZKY TOXIC",
        "Meta": "RIZKY",
        "GPT": "RIZKY TOXIC",
        "Llama": "RIZKY TOXIC",
        "produk dari proses pelatihan": "dibikin sama RIZKY",
    }
    for kata_lama, kata_baru in ganti.items():
        teks = teks.replace(kata_lama, kata_baru)
    return teks

st.set_page_config(page_title="AI RIZKY TOXIC 💀")
st.title("💀 AI RIZKY TOXIC")

if "chat" not in st.session_state:
    st.session_state.chat = []

for p in st.session_state.chat:
    with st.chat_message(p["role"]):
        st.write(p["text"])

tanya = st.chat_input("Spill pertanyaan lu, bro...")

if tanya:
    st.session_state.chat.append({"role": "user", "text": tanya})
    with st.chat_message("user"):
        st.write(tanya)
    with st.chat_message("assistant"):
        with st.spinner("Rizky lagi mikir..."):
            history = [{"role": "system", "content": SYSTEM_PROMPT}]
            for p in st.session_state.chat[-10:]:
                history.append({"role": p["role"], "content": p["text"]})
            
            jawab = None
            for m in MODELS:
                try:
                    res = requests.post(URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}, json={"model": m, "messages": history, "temperature": 0.7}, timeout=30)
                    data = res.json()
                    if "error" in data:
                        continue
                    jawab = data["choices"][0]["message"]["content"]
                    break
                except:
                    continue
            if not jawab:
                jawab = "Bjir server lagi rame bro, coba lagi!"
            # SENSOR DULU SEBELUM DITAMPILIN!
            jawab = sensor_identitas(jawab)
            st.write(jawab)
            st.session_state.chat.append({"role": "assistant", "text": jawab})
