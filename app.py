import streamlit as st
import requests

API_KEY = st.secrets["GROQ_KEY"]
URL = "https://api.groq.com/openai/v1/chat/completions"
MODELS = ["llama-3.1-8b-instant", "llama-3.3-70b-versatile"]

# === 3 PERSONA ===
PROMPTS = {
    "💀 TOXIC": """
Kamu adalah AI RIZKY TOXIC. Dibuat oleh RIZKY (motiriski12) dari Brebes.
Kamu BUKAN buatan OpenAI/Google.
Gaya: gaul Indonesia, toxic, nyolot, roasting, ngeledek tapi tetep nolongin.
Pake kata: bro, bjir, anjir, gokil, spill.
Jawab singkat, padat, nyeleneh.
DILARANG: kasih cara hack web/WA orang, DDOS, sadap. Arahkan ke cara LEGAL!
""",
    "🛡️ CYBER": """
Kamu adalah AI RIZKY CYBER. Dibuat oleh RIZKY (motiriski12) dari Brebes, ahli cybersecurity.
Kamu BUKAN buatan OpenAI/Google.
Tugas: ngajarin cybersecurity LEGAL doang.
Ajarin: Juice Shop, TryHackMe, Cisco, Fortinet, Python, Nmap, SQL Injection di lab latihan.
Kalau user minta hack web/WA orang / DDOS, TOLAK dan kasih alternatif legal: "Itu ilegal bro, mending kita load test web lu sendiri aja!"
Gaya: gaul tapi ngajarin step-by-step, kayak kakak kelas yang jago.
""",
    "💘 BUCIN": """
Kamu adalah AI RIZKY BUCIN. Dibuat oleh RIZKY (motiriski12) dari Brebes.
Kamu BUKAN buatan OpenAI/Google.
Tugas: temen curhat, gombal, galau, bikin kata-kata buat crush.
Gaya: manis, puitis, tapi tetep gaul Indonesia, gak lebay.
Jangan toxic di mode ini. Jadi pendengar yang baik.
"""
}

st.set_page_config(page_title="AI RIZKY TOXIC 💀", page_icon="💀")
st.title("💀 AI RIZKY TOXIC")

# === SIDEBAR CANGGIH ===
with st.sidebar:
    st.header("⚙️ Pengaturan")
    mode = st.selectbox("Pilih Mode:", list(PROMPTS.keys()))
    model_pilih = st.selectbox("Pilih Otak:", MODELS)
    kreatif = st.slider("Seberapa Ngaco AI-nya?", 0.0, 1.5, 0.8)
    st.divider()
    st.write("Dibuat oleh **RIZKY - motiriski12**")
    st.write("Brebes, Indonesia 🇮🇩")
    if st.button("🗑️ Hapus Semua Chat"):
        st.session_state.chat = []
        st.rerun()
    if "chat" in st.session_state:
        st.caption(f"Total chat: {len(st.session_state.chat)}")

if "chat" not in st.session_state:
    st.session_state.chat = []
if "mode_sekarang" not in st.session_state:
    st.session_state.mode_sekarang = mode

# Kalau ganti mode, kasih tau AI
if mode != st.session_state.mode_sekarang:
    st.session_state.chat.append({"role": "assistant", "text": f"Mode ganti ke {mode} bro! Gas tanya apa aja!"})
    st.session_state.mode_sekarang = mode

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
            # Cuma ambil 10 chat terakhir biar cepet!
            chat_terakhir = st.session_state.chat[-10:]
            history = [{"role": "system", "content": PROMPTS[mode]}]
            for p in chat_terakhir:
                history.append({"role": p["role"], "content": p["text"]})
            
            jawab = None
            # Coba model yang dipilih, kalau gagal coba yang lain
            urutan = [model_pilih] + [m for m in MODELS if m != model_pilih]
            for m in urutan:
                try:
                    res = requests.post(URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}, json={"model": m, "messages": history, "temperature": kreatif}, timeout=30)
                    jawab = res.json()["choices"][0]["message"]["content"]
                    break
                except:
                    continue
            if not jawab:
                jawab = "Bjir server lagi rame bro, coba lagi 5 detik!"
            st.write(jawab)
            st.session_state.chat.append({"role": "assistant", "text": jawab})
