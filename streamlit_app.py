import json
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open("data.json", "r", encoding="utf-8") as f:
    raw = f.read()
    print(repr(raw[:200]))
    
danger_key = [
    "ingin mati", "menyakiti diri", "bunuh diri", "tidak ingin hidup", "ingin mengakhiri"
]

def krisis_user(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in danger_key)

def tanggapan() -> str:
    for item in DATA:
        if item["kategori"] == "krisis":
            return item["respons"]
    return "Jangan berpikiran seperti itu! Dari ceritamu yang aku baca, aku itu hebat kok sudah bertahan disini. kamu juga kuat menanggung masalah itu. Jangan menyerah!"

korpus = []
pemilik = []
for i, item in enumerate(DATA):
    for k in item["keluhan"]:
        korpus.append(k.lower())
        pemilik.append(i)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(korpus)

def thinkraja(query: str, threshold: float = 0.15):
    q = vectorizer.transform([query.lower()])
    sims = cosine_similarity(q, X)[0]
    idx = sims.argmax()
    if sims[idx] < threshold:
        return None, sims[idx]
    return DATA[pemilik[idx]]["respons"], sims[idx]

def kalkulaotr(kategori: str) -> int:
    return nilai.get(kategori, nilai["tidak_cocok"])


st.info("projeck ini masih scripted, untuk mecoba ketik Hallo, yes, hal ramdom. mungkin membuat ai memakan beberapa waktu, jadi tunggu ya😊")
st.sidebar.title("psyfriend's AI")
st.sidebar.write("teman ceritamu")

if "simpan" not in st.session_state:
    st.session_state.simpan = []

promt = st.chat_input("Katakan apapun!")

if promt is not None:

    if krisis(promt):
        jawaban = thinkraja()

    else:
        jawaban, skor = cari_respons(promt)
        if jawaban is None:
            jawaban = ("Aku mendengarmu. Bisa ceritakan lebih lanjut? "
                       "Kalau berat, pertimbangkan bicara dengan profesional.")

    st.session_state.simpan.append(
        {"role": "user", "content": promt}
    )
    
    st.session_state.simpan.append(
        {"role": "assistant", "content": jawaban}
    )


for isi in st.session_state.simpan:
    with st.chat_message(isi["role"]):
        st.write(isi["content"])
