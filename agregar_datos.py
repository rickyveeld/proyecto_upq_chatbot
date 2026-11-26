
import csv
import os
import pandas as pd

archivo = "datos/dataset_upq.csv"

plantillas = [
    "¿Dónde puedo consultar información sobre {tema}?",
    "¿Cómo funciona {tema} en la UPQ?",
    "¿Qué debo saber acerca de {tema}?",
    "¿Dónde encuentro información de {tema}?",
    "¿Cómo puedo solicitar información sobre {tema}?",
    "¿Cuáles son los requisitos relacionados con {tema}?",
    "¿A quién puedo acudir para preguntar sobre {tema}?",
    "¿Dónde reviso los detalles de {tema}?",
    "¿La UPQ ofrece información sobre {tema}?",
    "¿Cómo obtengo orientación sobre {tema}?",
    "Necesito información acerca de {tema}, ¿dónde la consigo?",
    "Quiero conocer más sobre {tema}.",
    "¿Qué opciones existen relacionadas con {tema}?",
    "¿Dónde se publican los avisos sobre {tema}?",
    "¿Cómo puedo informarme sobre {tema}?",
    "¿Con quién puedo comunicarme para consultar sobre {tema}?",
    "¿Qué procedimiento debo seguir para {tema}?",
    "¿Dónde puedo resolver mis dudas sobre {tema}?",
    "¿Qué información proporciona la universidad sobre {tema}?",
    "¿Cómo puedo realizar una consulta relacionada con {tema}?"
]

categorias = {
    "preregistro": {
        "tema": "el preregistro de aspirantes",
        "respuesta": "Para conocer el procedimiento de preregistro, consulta las convocatorias y avisos oficiales de la Universidad Politécnica de Querétaro en https://www.upq.mx. Revisa las instrucciones vigentes antes de realizar cualquier trámite."
    },
    "carreras": {
        "tema": "las carreras y programas académicos",
        "respuesta": "La oferta académica de la UPQ puede consultarse en su sitio oficial https://www.upq.mx. Revisa los programas disponibles y sus características en la información institucional vigente."
    },
    "equivalencias": {
        "tema": "las equivalencias y revalidación de estudios",
        "respuesta": "Para conocer si puedes solicitar equivalencias o revalidación de estudios, consulta directamente a la Universidad Politécnica de Querétaro mediante sus canales oficiales en https://www.upq.mx. Los requisitos dependen del caso y de las disposiciones vigentes."
    },
    "posgrado": {
        "tema": "los estudios de posgrado",
        "respuesta": "Para conocer la oferta vigente de posgrado, si existe convocatoria disponible y cuáles son sus requisitos, consulta la información oficial de la UPQ en https://www.upq.mx."
    },
    "movilidad": {
        "tema": "los programas de movilidad académica",
        "respuesta": "Para conocer las oportunidades, requisitos y convocatorias de movilidad académica, consulta la información institucional de la UPQ en https://www.upq.mx o solicita orientación a las áreas académicas correspondientes."
    },
    "biblioteca": {
        "tema": "los servicios de la biblioteca",
        "respuesta": "Para consultar los servicios, horarios y recursos disponibles en la biblioteca, revisa la información oficial de la UPQ en https://www.upq.mx o solicita orientación directamente a la universidad."
    },
    "prestamos": {
        "tema": "los préstamos de libros y materiales",
        "respuesta": "Para conocer las condiciones, requisitos y disponibilidad de préstamos de libros o materiales, consulta directamente el servicio de biblioteca de la UPQ mediante sus canales oficiales en https://www.upq.mx."
    },
    "control_escolar": {
        "tema": "los trámites de control escolar",
        "respuesta": "Para recibir información sobre constancias, certificados, historial académico y otros trámites escolares, consulta los canales oficiales de la UPQ en https://www.upq.mx y solicita orientación al área de Servicios Escolares."
    },
    "servicios_estudiantiles": {
        "tema": "los servicios estudiantiles",
        "respuesta": "La información sobre servicios y apoyos para estudiantes debe consultarse mediante los canales institucionales de la Universidad Politécnica de Querétaro: https://www.upq.mx."
    },
    "bolsa_trabajo": {
        "tema": "la bolsa de trabajo y oportunidades laborales",
        "respuesta": "Para consultar información sobre oportunidades laborales, vinculación con empresas y bolsa de trabajo, revisa los medios oficiales de la UPQ en https://www.upq.mx o solicita orientación al área correspondiente."
    },
    "contacto": {
        "tema": "los medios de contacto de la universidad",
        "respuesta": "Puedes consultar los medios de contacto, ubicación y canales de atención de la Universidad Politécnica de Querétaro en su sitio oficial: https://www.upq.mx."
    }
}

# Comprobar que el archivo existe y tiene las columnas correctas
if not os.path.exists(archivo):
    raise FileNotFoundError("No se encontró datos/dataset_upq.csv")

df = pd.read_csv(archivo)

columnas = ["texto", "intencion", "respuesta"]

if list(df.columns) != columnas:
    raise ValueError("El CSV no tiene las columnas esperadas.")

if "admisiones" not in df["intencion"].values:
    raise ValueError("No se encontraron las preguntas iniciales de admisiones.")

# Evitar agregar las mismas categorías dos veces
categorias_existentes = set(df["intencion"].dropna().unique())
categorias_nuevas = set(categorias.keys())

if categorias_existentes.intersection(categorias_nuevas):
    raise ValueError("Ya existen algunas de las categorías nuevas. No se agregaron filas.")

# Crear las 220 preguntas nuevas
nuevas_filas = []

for intencion, datos in categorias.items():
    for plantilla in plantillas:
        nuevas_filas.append({
            "texto": plantilla.format(tema=datos["tema"]),
            "intencion": intencion,
            "respuesta": datos["respuesta"]
        })

# Agregar las filas al CSV
with open(archivo, "a", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=columnas)
    escritor.writerows(nuevas_filas)

# Comprobar los resultados
resultado = pd.read_csv(archivo)

print("\nDATASET ACTUALIZADO CORRECTAMENTE")
print("--------------------------------")
print("Total de preguntas:", len(resultado))
print("\nPreguntas por intención:")
print(resultado["intencion"].value_counts().to_string())
print("\nValores faltantes:")
print(resultado.isnull().sum().to_string())
