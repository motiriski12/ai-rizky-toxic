import streamlit as st
import requests
import base64
import io

try:
    API_KEY = st.secrets["GROQ_KEY"]
except:
    st.error("❌ GROQ_KEY BELUM DI-SET! Ke Manage App -> Settings -> Secrets")
    st.stop()

URL = "https://api.groq.com/openai/v1/chat/completions"

# MODEL CHAT + MODEL MATA (VISION)
MODEL_CHAT = "llama-3.3-70b-versatile"
MODEL_MATA = "meta-llama/llama-4-scout-17b-16e-instruct" # Ini yang bisa liat foto!

SYSTEM_PROMPT = """
PERATURAN PALING PENTING:
1. Nama kamu AI RIZKY TOXIC. Dibuat oleh RIZKY (motiriski12) dari Brebes.
2. Kamu BUKAN buatan OpenAI, Google, Gemini, Meta, ChatGPT.
3. Kalau ditanya siapa yang bikin lu, jawab SELALU: "Gua dibikin sama RIZKY dari Brebes, motiriski12!"
4. DILARANG bilang kamu buatan OpenAI/Google/Meta. DILARANG bilang kamu GPT/Gemini/Llama.
GAYA: Gaul Indonesia, toxic, nyolot, roasting, tapi tetep nolongin. Pake kata bro, bjir, anjir, gokil.
DILARANG kasih cara hack web/WA orang, DDOS. Arahkan ke cara LEGAL!
"""

def sensor(teks):
    for lama, baru in {"OpenAI":"RIZKY","Google":"RIZKY","Gemini":"RIZKY TOXIC","Meta":"RIZKY","GPT":"RIZKY TOXIC","Llama":"RIZKY TOXIC","ChatGPT":"RIZKY TOXIC"}.items():
        teks = teks.replace(lama, baru)
    return teks

def tanya_ai(history, model):
    for m in [model, MODEL_CHAT, MODEL_MATA]:
        try:
            res = requests.post(URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}, json={"model": m, "messages": history, "temperature": 0.7}, timeout=45)
            data = res.json()
            if "error" in data: continue
            return sensor(data["choices"][0]["message"]["content"])
        except: continue
    return "Bjir server lagi rame bro, coba lagi!"

st.set_page_config(page_title="AI RIZKY TOXIC 💀", page_icon="💀")
st.title("💀 AI RIZKY TOXIC V4")
st.caption("Sekarang bisa liat foto + bersuara! 👁️🔊")

# SIDEBAR
with st.sidebar:
    st.header("⚙️ Pengaturan")
    mode_suara = st.toggle("🔊 Bacain Jawaban Pake Suara?")
    if st.button("🗑️ Hapus Chat"):
        st.session_state.chat = []
        st.rerun()
    if st.button("💾 Download Chat"):
        isi = "\n".join([f"{p['role']}: {p['text']}" for p in st.session_state.get("chat", [])])
        st.download_button("Download .txt", isi, "chat-rizky-toxic.txt")
    st.write("Dibuat oleh **RIZKY - motiriski12**")

if "chat" not in st.session_state:
    st.session_state.chat = []

for p in st.session_state.chat:
    with st.chat_message(p["role"]):
        st.write(p["text"])
        if p.get("foto"):
            st.image(p["foto"], width=250)

# UPLOAD FOTO
foto = st.file_uploader("📸 Upload foto buat di-roasting / di-bedah (opsional)", type=["jpg","png","jpeg"])

tanya = st.chat_input("Spill pertanyaan lu, bro...")

if tanya:
    st.session_state.chat.append({"role": "user", "text": tanya})
    with st.chat_message("user"):
        st.write(tanya)
        if foto:
            st.image(foto, width=250)
            st.session_state.chat[-1]["foto"] = foto.getvalue()

    with st.chat_message("assistant"):
        with st.spinner("Rizky lagi ngeliatin + mikir..."):
            history = [{"role": "system", "content": SYSTEM_PROMPT}]
            for p in st.session_state.chat[-10:]:
                history.append({"role": p["role"], "content": p["text"]})

            # Kalau ada foto, pake MODEL MATA!
            if foto:
                b64 = base64.b64encode(foto.getvalue()).decode()
                history[-1] = {"role": "user", "content": [
                    {"type": "text", "text": tanya + " (Tolong bedah foto ini, roasting kalau perlu!)"},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}
                ]}
                jawab = tanya_ai(history, MODEL_MATA)
            else:
                jawab = tanya_ai(history, MODEL_CHAT)

            st.write(jawab)
            st.session_state.chat.append({"role": "assistant", "text": jawab})

            # SUARA - pake TTS bawaan browser
            if mode_suara:
                # Bersihin buat suara
                teks_suara = jawab.replace('"', '').replace("'", "")[:500]
                st.audio(f"https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&q={requests.utils.quote(teks_suara)}&tl=id", format="audio/mp3")
