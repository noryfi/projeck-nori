import streamlit as st

import streamlit as st

st.info("projeck ini masih scripted, untuk mecoba ketik Hallo, yes, hal ramdom. mungkin membuat ai memakan beberapa waktu, jadi tunggu ya😊")
st.sidebar.title("psyfriend's AI")
st.sidebar.write("teman ceritamu")

if "simpan" not in st.session_state:
    st.session_state.simpan = []

promt = st.chat_input("Katakan apapun!")

if promt is not None:

    if "hallo" in promt.lower():
        jawaban = "Hallo, how can I help?"

    elif "yes" in promt.lower():
        jawaban = "What help do you need?"

    else:
        jawaban = "What?"

    kanan, kiri = st.columns([1,2])
    with kanan:
        st.session_state.simpan.append(
            {"role": "user", "content": promt}
        )

    kanan, kiri = st.columns([2,1])
    with kanan:
        st.session_state.simpan.append(
            {"role": "assistant", "content": jawaban}
        )


for isi in st.session_state.simpan:
    with st.chat_message(isi["role"]):
        st.write(isi["content"])
