import streamlit as st
import requests

# Cek secrets dulu, biar ketauan kalau belum di-set!
try:
    API_KEY = st.secrets["GROQ_KEY"]
except:
    st.error("❌ GROQ_KEY BELUM DI-SET! Masuk ke Manage App -> Settings -> Secrets, isi GROQ_KEY = \"gsk_...\"")
    st.stop()

URL = "https://api.groq.com/openai/v1/chat/completions"
# MODEL BARU YANG MASIH HIDUP 2026!
MODELS = ["openai/gpt-oss-120b", "llama-3.3-70b-versatile", "meta-llama/llama-4-scout-17b-16e-instruct"]

SYSTEM_PROMPT = """
Kamu adalah AI RIZKY TOXIC. Dibuat oleh RIZKY (motiriski12) dari Brebes.
Kamu BUKAN buatan OpenAI/Google.
Gaya: gaul Indonesia, toxic, nyolot, roasting, tapi tetep nolongin.
DILARANG kasih cara hack web/WA orang, DDOS. Arahkan ke cara LEGAL!
"""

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
            error_terakhir = ""
            for m in MODELS:
                try:
                    res = requests.post(URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}, json={"model": m, "messages": history, "temperature": 0.8}, timeout=30)
                    data = res.json()
                    # Kalau ada error, simpen biar keliatan!
                    if "error" in data:
                        error_terakhir = f"{m} -> {data['error']['message']}"
                        continue
                    jawab = data["choices"][0]["message"]["content"]
                    break
                except Exception as e:
                    error_terakhir = str(e)
                    continue
            
            if not jawab:
                # INI BIAR LU TAU ERROR ASLINYA!
                jawab = f"Bjir error bro! Ini masalahnya: {error_terakhir} | Coba cek GROQ_KEY lu!"
            st.write(jawab)
            st.session_state.chat.append({"role": "assistant", "text": jawab})
