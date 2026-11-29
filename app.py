import streamlit as st
import requests
import base64
import json
import os

API_KEY = st.secrets["GROQ_KEY"]
URL_CHAT = "https://api.groq.com/openai/v1/chat/completions"
URL_SUARA = "https://api.groq.com/openai/v1/audio/transcriptions"
MODEL_CHAT = "llama-3.3-70b-versatile"
MODEL_MATA = "llama-3.2-11b-vision-preview"
MODEL_TELINGA = "whisper-large-v3"
FILE_INGATAN = "ingatan_rizky.json"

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

if "memory_db" not in st.session_state:
    st.session_state.memory_db = load_ingatan()

SYSTEM_PROMPT = """
PERATURAN PALING PENTING:
1. Nama kamu AI RIZKY TOXIC. Dibuat oleh RIZKY (motiriski12) dari Brebes.
2. Kamu BUKAN buatan OpenAI, Google, Gemini, Meta, ChatGPT.
3. Kalau ditanya siapa yang bikin lu, jawab SELALU: "Gua dibikin sama RIZKY dari Brebes, motiriski12!"
4. DILARANG bilang kamu buatan OpenAI/Google/Meta. DILARANG bilang kamu GPT/Gemini/Llama.
5. KAMU PUNYA INGATAN JANGKA PANJANG!
GAYA: Gaul Indonesia, toxic, nyolot, roasting, tapi tetep nolongin. Jawab SINGKAT MAX 3 KALIMAT! Pake kata bro, bjir, anjir, gokil.
DILARANG kasih cara hack web/WA orang, DDOS. Arahkan ke cara LEGAL!
"""
def sensor(teks):
    for lama, baru in {"OpenAI":"RIZKY","Google":"RIZKY","Gemini":"RIZKY TOXIC","Meta":"RIZKY","GPT":"RIZKY TOXIC","Llama":"RIZKY TOXIC","ChatGPT":"RIZKY TOXIC"}.items():
        teks = teks.replace(lama, baru)
    return teks
def dapet_rank(j):
    if j >= 30: return "👑 RAJA TOXIC"
    if j >= 15: return "🔥 SUHU TOXIC"
    if j >= 5: return "😎 JAGOAN"
    if j >= 1: return "🐣 NEWBIE"
    return "👻 BELUM CHAT"
def bikin_suara(teks):
    teks = teks[:400].replace('"','').replace("'","")
    return f"https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&q={requests.utils.quote(teks)}&tl=id"
def dengerin_suara(file_suara):
    try:
        files = {"file": ("suara.wav", file_suara, "audio/wav")}
        data = {"model": MODEL_TELINGA, "language": "id"}
        res = requests.post(URL_SUARA, headers={"Authorization": f"Bearer {API_KEY}"}, files=files, data=data, timeout=30)
        return res.json().get("text", "")
    except: return ""

st.set_page_config(page_title="AI RIZKY TOXIC V8", page_icon="💀", layout="centered", initial_sidebar_state="collapsed")

# === KODE PWA V8 - BIKIN JADI APK! ===
st.markdown("""
<link rel="manifest" href="data:application/manifest+json,{%22name%22:%22AI%20RIZKY%20TOXIC%22,%22short_name%22:%22RIZKY%20TOXIC%22,%22display%22:%22standalone%22,%22background_color%22:%22%23000A1A%22,%22theme_color%22:%22%2300D4FF%22,%22start_url%22:%22.%22}">
<meta name="theme-color" content="#00D4FF">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="RIZKY TOXIC">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<style>
/* BIKIN KAYAK APP BENERAN - HILANGIN PADDING ATAS */
.block-container { padding-top: 1rem !important; padding-bottom: 1rem !important; }
header { visibility: hidden; }
footer { visibility: hidden; }
/* TOMBOL INSTALL */
.install-box { background: linear-gradient(90deg, #00D4FF, #0066FF); padding: 12px; border-radius: 12px; text-align: center; color: white; font-weight: bold; margin-bottom: 10px; }
</style>
""", unsafe_allow_html=True)

if "nama" not in st.session_state:
    st.markdown('<div class="install-box">📱 AI RIZKY TOXIC V8 - BISA DI-INSTALL JADI APK!</div>', unsafe_allow_html=True)
    st.title("🧠 AI RIZKY TOXIC V8")
    st.write("AI yang inget lu selamanya! Masuk dulu!")
    st.info("💡 CARA INSTALL JADI APK:\n1. Pencet titik 3 di Chrome\n2. Pencet 'Tambahkan ke Layar Utama' / 'Install App'\n3. Selesai! Icon 💀 muncul di HP lu!")
    nama = st.text_input("Nama lu siapa?")
    if st.button("🚀 GAS MASUK!", use_container_width=True):
        if nama.strip():
            st.session_state.nama = nama.strip()
            data_user = st.session_state.memory_db.get(nama.strip(), {"chat": [], "hitung": 0, "fakta": ""})
            st.session_state.chat = data_user.get("chat", [])
            st.session_state.hitung = data_user.get("hitung", 0)
            st.session_state.fakta = data_user.get("fakta", "")
            if "leaderboard" not in st.session_state: st.session_state.leaderboard = {}
            st.rerun()
        else: st.warning("Isi nama dulu bro!")
    st.stop()

st.title("🧠 AI RIZKY TOXIC V8")
st.caption(f"Halo {st.session_state.nama}! Rank: {dapet_rank(st.session_state.get('hitung',0))}")

with st.sidebar:
    st.header(f"👤 {st.session_state.nama}")
    st.write(f"Rank: **{dapet_rank(st.session_state.get('hitung',0))}** | Chat: **{st.session_state.get('hitung',0)}**")
    if st.session_state.get("fakta"): st.info(f"🧠 Ingetan:\n{st.session_state.fakta}")
    st.divider()
    st.header("🏆 LEADERBOARD")
    lb = st.session_state.get("leaderboard", {})
    lb[st.session_state.nama] = st.session_state.get('hitung',0)
    for i,(n,c) in enumerate(sorted(lb.items(), key=lambda x: x[1], reverse=True)[:5]):
        st.write(f"{['🥇','🥈','🥉','4.','5.'][i]} **{n}** - {c} chat")
    st.divider()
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
        if p.get("suara"): st.audio(p["suara"], format="audio/mp3")

col1, col2 = st.columns([3,1])
with col1: foto = st.file_uploader("📸 Foto", type=["jpg","png","jpeg"])
with col2: suara_user = st.audio_input("🎤 Ngomong")
tanya = st.chat_input(f"Gas, {st.session_state.nama}...")

if suara_user and "sudah" not in st.session_state:
    st.session_state.sudah = True
    tanya_suara = dengerin_suara(suara_user.getvalue())
    if tanya_suara: tanya = tanya_suara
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
            history = [{"role": "system", "content": SYSTEM_PROMPT + f"\nFAKTA USER: {st.session_state.get('fakta','-')} User namanya {st.session_state.nama}."}]
            for p in st.session_state.chat[-6:]: history.append({"role": p["role"], "content": p["text"]})
            jawab = None
            daftar = [MODEL_MATA, MODEL_CHAT] if foto else [MODEL_CHAT]
            for m in daftar:
                try:
                    if foto:
                        b64 = base64.b64encode(foto.getvalue()).decode()
                        history[-1] = {"role": "user", "content": [{"type": "text", "text": tanya + " Bedah foto ini!"}, {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}]}
                    res = requests.post(URL_CHAT, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}, json={"model": m, "messages": history, "temperature": 0.7}, timeout=30)
                    data = res.json()
                    if "error" in data: continue
                    jawab = sensor(data["choices"][0]["message"]["content"]); break
                except: continue
            if not jawab: jawab = "Bjir server lagi rame, diemin 1 menit bro!"
            st.write(jawab)
            link_suara = bikin_suara(jawab)
            if mode_suara: st.audio(link_suara, format="audio/mp3", autoplay=True)
            st.session_state.chat.append({"role": "assistant", "text": jawab, "suara": link_suara})
            st.session_state.memory_db[st.session_state.nama] = {"chat": st.session_state.chat, "hitung": st.session_state.hitung, "fakta": st.session_state.get("fakta","")}
            save_ingatan(st.session_state.memory_db)
            st.rerun()
