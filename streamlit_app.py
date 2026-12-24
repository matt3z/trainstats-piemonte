import streamlit as st

NUOVO = "https://trainstatspiemonte.it"

st.set_page_config(page_title="TrainStats Piemonte si è spostato", page_icon="🚆", layout="centered")

st.title("🚆 TrainStats Piemonte ha un nuovo indirizzo")
st.write(
    "Il portale è stato completamente rinnovato e ora si trova su "
    f"**[trainstatspiemonte.it]({NUOVO})**: nuove statistiche, "
    "con un'interfaccia più moderna e intuitiva."
)
st.link_button("Vai al nuovo sito →", NUOVO, type="primary")
st.caption("Aggiorna i tuoi preferiti: questo indirizzo non viene più aggiornato.")
