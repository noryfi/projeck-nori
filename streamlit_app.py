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

    
    st.session_state.simpan.append(
        {"role": "user", "content": promt}
    )

    
    st.session_state.simpan.append(
        {"role": "assistant", "content": jawaban}
    )


for isi in st.session_state.simpan:
    with st.chat_message(isi["role"]):
        st.write(isi["content"])
