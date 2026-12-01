
import streamlit as st
import pandas as pd
import joblib
import re
from pathlib import Path

# Configuración de la aplicación
st.set_page_config(
    page_title="Chatbot UPQ",
    page_icon="🎓",
    layout="centered"
)

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent

# Cargar modelo y vectorizador
modelo = joblib.load(BASE_DIR / "modelos" / "modelo.pkl")
vectorizador = joblib.load(BASE_DIR / "modelos" / "vectorizador.pkl")

# Umbral provisional de similitud
UMBRAL_SIMILITUD = 0.20

# Cargar dataset V4
df = pd.read_csv(
    BASE_DIR / "datos" / "dataset_upq_v4.csv",
    encoding="utf-8-sig"
)

# Limpiar texto
def limpiar_texto(texto):
    texto = str(texto).lower()
    texto = re.sub(r"[^\w\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()


# Interfaz
st.title("🎓 Chatbot de la UPQ")
st.write("Asistente virtual para consultar información universitaria.")

st.divider()

pregunta = st.text_input(
    "Escribe tu pregunta:",
    placeholder="Ejemplo: ¿Qué carreras ofrece la UPQ?"
)

if st.button("Consultar"):

    if pregunta.strip():

        # Procesar pregunta
        pregunta_limpia = limpiar_texto(pregunta)

        pregunta_vectorizada = vectorizador.transform(
            [pregunta_limpia]
        )

        # Clasificar intención
        intencion = modelo.predict(pregunta_vectorizada)[0]

        # Recuperar preguntas de la intención detectada
        preguntas_intencion = df[
            df["intencion"] == intencion
        ].copy()

        if preguntas_intencion.empty:

            st.warning(
                "No encontré información suficiente para responder. "
                "Consulta los canales oficiales de la UPQ."
            )

        else:

            # Comparar similitud con las preguntas del dataset
            preguntas_vectorizadas = vectorizador.transform(
                preguntas_intencion["texto"].apply(limpiar_texto)
            )

            similitudes = (
                preguntas_vectorizadas @ pregunta_vectorizada.T
            ).toarray().flatten()

            indice_mejor_respuesta = similitudes.argmax()
            mejor_similitud = similitudes[indice_mejor_respuesta]

            # Validar similitud
            if mejor_similitud < UMBRAL_SIMILITUD:

                st.warning(
                    "No estoy seguro de haber entendido tu pregunta. "
                    "Intenta formularla de otra manera o consulta "
                    "los canales oficiales de la UPQ."
                )

            else:

                respuesta = preguntas_intencion.iloc[
                    indice_mejor_respuesta
                ]["respuesta"]

                st.subheader("Respuesta")
                st.write(respuesta)

                st.caption(
                    "Intención identificada: " + str(intencion)
                )

                st.caption(
                    f"Similitud con la pregunta registrada: "
                    f"{mejor_similitud:.2%}"
                )

    else:

        st.warning("Por favor, escribe una pregunta.")
