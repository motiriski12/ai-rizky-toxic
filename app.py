import streamlit as st
import requests
import base64
import json
import os
import io

API_KEY = st.secrets["GROQ_KEY"]
URL_CHAT = "https://api.groq.com/openai/v1/chat/completions"
URL_SUARA = "https://api.groq.com/openai/v1/audio/transcriptions"
FILE_INGATAN = "ingatan_rizky.json"
MODELS = ["meta-llama/llama-4-scout-17b-16e-instruct", "openai/gpt-oss-120b", "llama-3.3-70b-versatile"]
MODEL_TELINGA = "whisper-large-v3-turbo"

SYSTEM_PROMPT = """Nama kamu AI RIZKY TOXIC. Dibuat oleh RIZKY (motiriski12) dari Brebes. Kamu BUKAN buatan OpenAI, Google, Gemini, Meta, ChatGPT. Kalau ditanya siapa yang bikin lu, jawab SELALU: "Gua dibikin sama RIZKY dari Brebes, motiriski12!" GAYA: Gaul Indonesia, toxic, nyolot, roasting, tapi tetep nolongin. Jawab SINGKAT MAX 3 KALIMAT! Pake kata bro, bjir, anjir, gokil. DILARANG kasih cara hack web/WA orang, DDOS."""

def sensor(teks):
    for lama, baru in {"OpenAI":"RIZKY","Google":"RIZKY","Gemini":"RIZKY TOXIC","Meta":"RIZKY","GPT":"RIZKY TOXIC","Llama":"RIZKY TOXIC","ChatGPT":"RIZKY TOXIC"}.items():
        teks = teks.replace(lama, baru)
    return teks
def load_ingatan():
    if os.path.exists(FILE_INGATAN):
        try:
            with open(FILE_INGATAN, "r") as f: return json.load(f)
        except: return {}
    return {}
def save_ingatan(data):
    try:
        with open(FILE_INGATAN, "w") as f: json.dump(data, f)
    except: pass
def dapet_rank(j):
    if j >= 30: return "👑 RAJA TOXIC"
    if j >= 15: return "🔥 SUHU TOXIC"
    if j >= 5: return "😎 JAGOAN"
    if j >= 1: return "🐣 NEWBIE"
    return "👻 BELUM CHAT"
def bikin_suara(teks):
    try:
        from gtts import gTTS
        mp3 = io.BytesIO()
        gTTS(text=teks[:400], lang='id').write_to_fp(mp3)
        return mp3.getvalue()
    except: return None
def dengerin_suara(f):
    try:
        files = {"file": ("suara.wav", f, "audio/wav")}
        res = requests.post(URL_SUARA, headers={"Authorization": f"Bearer {API_KEY}"}, files=files, data={"model": MODEL_TELINGA, "language": "id"}, timeout=30)
        return res.json().get("text", "")
    except: return ""

if "memory_db" not in st.session_state:
    st.session_state.memory_db = load_ingatan()
st.set_page_config(page_title="AI RIZKY TOXIC V10", page_icon="💀")
st.markdown("<style>header{visibility:hidden;}footer{visibility:hidden;}</style>", unsafe_allow_html=True)

if "nama" not in st.session_state:
    st.title("💀 AI RIZKY TOXIC V10")
    st.write("Login + Suara + Foto + Ingatan Selamanya!")
    nama = st.text_input("Nama lu siapa?")
    if st.button("🚀 GAS MASUK!", use_container_width=True):
        if nama.strip():
            st.session_state.nama = nama.strip()
            d = st.session_state.memory_db.get(nama.strip(), {"chat": [], "hitung": 0, "fakta": ""})
            st.session_state.chat = d.get("chat", [])
            st.session_state.hitung = d.get("hitung", 0)
            st.session_state.fakta = d.get("fakta", "")
            st.rerun()
        else: st.warning("Isi nama dulu bro!")
    st.stop()

st.title("💀 AI RIZKY TOXIC V10")
st.caption(f"Halo {st.session_state.nama}! Rank: {dapet_rank(st.session_state.get('hitung',0))}")

with st.sidebar:
    st.header(f"👤 {st.session_state.nama}")
    st.write(f"Rank: **{dapet_rank(st.session_state.get('hitung',0))}** | Chat: **{st.session_state.get('hitung',0)}**")
    if st.session_state.get("fakta"): st.info(f"🧠 Ingetan:\n{st.session_state.fakta}")
    st.divider()
    st.header("🏆 LEADERBOARD")
    lb = {}
    lb[st.session_state.nama] = st.session_state.get('hitung',0)
    for i,(n,c) in enumerate(sorted(lb.items(), key=lambda x: x[1], reverse=True)[:5]):
        st.write(f"{['🥇','🥈','🥉','4.','5.'][i]} **{n}** - {c} chat")
    mode_suara = st.toggle("🔊 Auto Putar Suara?", value=True)
    st.download_button("💾 Download Otak AI", json.dumps(st.session_state.memory_db), "otak-rizky.json")
    if st.button("🗑️ Hapus Chat"):
        st.session_state.chat = []; st.session_state.fakta = ""; st.session_state.hitung = 0; st.rerun()
    if st.button("🚪 Ganti Nama"):
        st.session_state.memory_db[st.session_state.nama] = {"chat": st.session_state.chat, "hitung": st.session_state.hitung, "fakta": st.session_state.get("fakta","")}
        save_ingatan(st.session_state.memory_db)
        del st.session_state.nama; st.rerun()
    st.write("Dibuat oleh **RIZKY - motiriski12**")

if "chat" not in st.session_state: st.session_state.chat = []
if "hitung" not in st.session_state: st.session_state.hitung = 0
if "fakta" not in st.session_state: st.session_state.fakta = ""

for p in st.session_state.chat:
    with st.chat_message(p["role"]):
        st.write(p["text"])
        if p.get("suara_bytes"): st.audio(p["suara_bytes"], format="audio/mp3")

col1, col2 = st.columns([3,1])
with col1: foto = st.file_uploader("📸 Foto", type=["jpg","png","jpeg"])
with col2: suara_user = st.audio_input("🎤 Ngomong")
tanya = st.chat_input(f"Gas, {st.session_state.nama}...")

if suara_user and "sudah" not in st.session_state:
    st.session_state.sudah = True
    ts = dengerin_suara(suara_user.getvalue())
    if ts: tanya = ts
    del st.session_state.sudah; st.rerun()

if tanya:
    st.session_state.chat.append({"role": "user", "text": tanya})
    st.session_state.hitung += 1
    if any(k in tanya.lower() for k in ["gua suka", "aku suka", "hobi gua", "gue tinggal", "gua tinggal"]):
        st.session_state.fakta = (st.session_state.fakta + " | " + tanya)[:500]
    with st.chat_message("user"):
        st.write(tanya)
        if foto: st.image(foto, width=250)
    with st.chat_message("assistant"):
        with st.spinner("Rizky lagi mikir..."):
            history = [{"role": "system", "content": SYSTEM_PROMPT + f" FAKTA: {st.session_state.get('fakta','-')} User: {st.session_state.nama}."}]
            for p in st.session_state.chat[-6:]: history.append({"role": p["role"], "content": p["text"]})
            jawab = None
            error_asli = ""
            for m in MODELS:
                try:
                    payload = {"model": m, "messages": history, "temperature": 0.7, "max_tokens": 800}
                    if foto and "scout" in m:
                        b64 = base64.b64encode(foto.getvalue()).decode()
                        payload["messages"][-1] = {"role": "user", "content": [{"type": "text", "text": tanya + " Bedah foto ini!"}, {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}]}
                    res = requests.post(URL_CHAT, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}, json=payload, timeout=30)
                    data = res.json()
                    if "error" in data:
                        error_asli = data["error"]["message"]; continue
                    jawab = sensor(data["choices"][0]["message"]["content"]); break
                except Exception as e:
                    error_asli = str(e); continue
            if not jawab: jawab = f"ERROR ASLI: {error_asli[:200]}"
            st.write(jawab)
            sb = bikin_suara(jawab) if mode_suara else None
            if sb: st.audio(sb, format="audio/mp3", autoplay=True)
            st.session_state.chat.append({"role": "assistant", "text": jawab, "suara_bytes": sb})
            st.session_state.memory_db[st.session_state.nama] = {"chat": [{"role": c["role"], "text": c["text"]} for c in st.session_state.chat], "hitung": st.session_state.hitung, "fakta": st.session_state.get("fakta","")}
            save_ingatan(st.session_state.memory_db)
            st.rerun()
