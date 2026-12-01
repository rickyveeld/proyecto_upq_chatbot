
import streamlit as st
import pandas as pd
import joblib
import re
from pathlib import Path

st.set_page_config(
    page_title="Chatbot UPQ",
    page_icon="🎓",
    layout="centered"
)

BASE_DIR = Path(__file__).resolve().parent

modelo = joblib.load(BASE_DIR / "modelos" / "modelo.pkl")
vectorizador = joblib.load(BASE_DIR / "modelos" / "vectorizador.pkl")

df = pd.read_csv(
    BASE_DIR / "datos" / "dataset_upq_v3.csv",
    encoding="utf-8-sig"
)

def limpiar_texto(texto):
    texto = str(texto).lower()
    texto = re.sub(r"[^\w\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()

st.title("🎓 Chatbot de la UPQ")
st.write("Asistente virtual para consultar información universitaria.")

st.divider()

pregunta = st.text_input(
    "Escribe tu pregunta:",
    placeholder="Ejemplo: ¿Qué carreras ofrece la UPQ?"
)

if st.button("Consultar"):
    if pregunta.strip():

        pregunta_limpia = limpiar_texto(pregunta)
        pregunta_vectorizada = vectorizador.transform(
            [pregunta_limpia]
        )

        intencion = modelo.predict(pregunta_vectorizada)[0]

        respuesta = df.loc[
            df["intencion"] == intencion,
            "respuesta"
        ].iloc[0]

        st.subheader("Respuesta")
        st.write(respuesta)

        st.caption("Intención identificada: " + intencion)

    else:
        st.warning("Por favor, escribe una pregunta.")
