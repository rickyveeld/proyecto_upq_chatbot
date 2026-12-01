
import pandas as pd
from pathlib import Path

# Archivo que contiene las primeras 80 preguntas
ruta = Path("datos/dataset_upq_v2.csv")

# Preguntas nuevas por intención
preguntas = {

    "posgrado": [
        "¿La UPQ cuenta con estudios de posgrado?",
        "¿Qué opciones de posgrado ofrece la universidad?",
        "Me interesa estudiar una maestría en la UPQ.",
        "¿Dónde puedo consultar la oferta de posgrado?",
        "¿La universidad tiene programas para egresados?",
        "¿Puedo continuar mis estudios después de terminar la ingeniería?",
        "¿Qué necesito para ingresar a un posgrado?",
        "¿Dónde encuentro información sobre maestrías?",
        "¿Hay estudios de especialización en la UPQ?",
        "¿Cómo puedo solicitar información sobre posgrados?",
        "¿La universidad ofrece educación después de la licenciatura?",
        "Quiero conocer los programas de estudios avanzados.",
        "¿Existen convocatorias para ingresar a una maestría?",
        "¿Dónde puedo revisar los requisitos de posgrado?",
        "¿Hay opciones para estudiar y trabajar al mismo tiempo?",
        "¿La UPQ tiene programas de formación profesional avanzada?",
        "¿Cómo puedo saber si hay inscripciones para posgrado?",
        "Me gustaría obtener información sobre una maestría.",
        "¿Qué alternativas académicas existen para los egresados?",
        "¿Con quién puedo comunicarme para conocer los posgrados?"
    ],

    "movilidad": [
        "¿La UPQ tiene programas de movilidad estudiantil?",
        "Quiero estudiar un semestre en otra universidad.",
        "¿Puedo realizar un intercambio académico?",
        "¿Cómo puedo participar en movilidad?",
        "¿Qué requisitos necesito para hacer un intercambio?",
        "¿La universidad tiene convenios con otras instituciones?",
        "¿Puedo estudiar temporalmente en otra universidad?",
        "¿Dónde consulto las convocatorias de movilidad?",
        "¿Existen intercambios con universidades extranjeras?",
        "Me interesa participar en un programa internacional.",
        "¿Puedo cursar materias en otra institución?",
        "¿Cómo se solicita una estancia académica?",
        "¿Hay oportunidades de movilidad nacional?",
        "¿La UPQ apoya a los alumnos que quieren hacer intercambios?",
        "¿Dónde puedo recibir orientación sobre movilidad?",
        "¿Qué documentos se necesitan para un intercambio?",
        "¿Puedo realizar movilidad durante mi carrera?",
        "¿Cómo puedo conocer los convenios académicos disponibles?",
        "¿Hay programas para estudiar en el extranjero?",
        "Quiero saber si puedo salir de intercambio como estudiante."
    ],

    "biblioteca": [
        "¿Dónde se encuentra la biblioteca de la UPQ?",
        "¿La universidad cuenta con una biblioteca?",
        "¿Cómo puedo consultar el catálogo de libros?",
        "¿Qué recursos de consulta ofrece la biblioteca?",
        "¿Puedo utilizar la biblioteca aunque no tenga clase?",
        "¿Hay libros disponibles para estudiar ingeniería?",
        "¿Dónde puedo consultar material académico?",
        "¿La biblioteca cuenta con recursos digitales?",
        "¿Cómo puedo buscar un libro en la biblioteca?",
        "¿Puedo consultar revistas académicas en la universidad?",
        "¿Qué servicios ofrece la biblioteca universitaria?",
        "¿Hay computadoras disponibles para consultar información?",
        "¿Dónde puedo encontrar material para mis tareas?",
        "¿La biblioteca tiene libros de programación?",
        "¿Puedo estudiar dentro de las instalaciones de la biblioteca?",
        "¿Cómo puedo conocer los horarios de la biblioteca?",
        "¿Existe un catálogo digital de libros?",
        "¿La biblioteca tiene material de investigación?",
        "¿Dónde puedo pedir ayuda para encontrar un libro?",
        "Quiero conocer los recursos de la biblioteca universitaria."
    ],

    "prestamos": [
        "¿Cómo puedo solicitar un préstamo de libros?",
        "¿Puedo llevarme libros de la biblioteca a casa?",
        "¿Cuánto tiempo puedo conservar un libro prestado?",
        "¿Cómo se realiza la devolución de un libro?",
        "¿Puedo renovar el préstamo de un libro?",
        "¿Qué sucede si entrego un libro después de la fecha indicada?",
        "¿Necesito una credencial para solicitar préstamos?",
        "¿Cómo puedo saber si un libro está disponible para préstamo?",
        "¿Puedo solicitar varios libros al mismo tiempo?",
        "¿Dónde consulto las reglas de préstamo de la biblioteca?",
        "¿Qué hago si pierdo un libro que me prestaron?",
        "¿Se pueden reservar libros que están prestados?",
        "¿Cómo puedo revisar la fecha de devolución?",
        "¿La biblioteca presta material para estudiar?",
        "¿Puedo pedir prestado un libro durante las vacaciones?",
        "¿Qué requisitos existen para utilizar el servicio de préstamo?",
        "¿Dónde puedo preguntar sobre la renovación de libros?",
        "¿Cómo puedo reportar un problema con un préstamo?",
        "¿Hay algún procedimiento para devolver material prestado?",
        "Necesito información sobre los préstamos de biblioteca."
    ],

    "control_escolar": [
        "¿Dónde se encuentra el departamento de servicios escolares?",
        "¿Cómo puedo solicitar una constancia de estudios?",
        "¿Dónde puedo consultar mis calificaciones?",
        "¿Cómo puedo obtener mi historial académico?",
        "¿Con quién reviso un problema con mis materias inscritas?",
        "¿Cómo puedo solicitar un certificado de estudios?",
        "¿Dónde puedo consultar mi situación académica?",
        "¿Qué debo hacer para corregir mis datos escolares?",
        "¿Cómo puedo tramitar una baja de materias?",
        "¿Dónde puedo solicitar información sobre reinscripciones?",
        "¿Cómo puedo comprobar que estoy inscrito en la universidad?",
        "¿A quién debo acudir si tengo un error en mis calificaciones?",
        "¿Cómo puedo consultar mi avance académico?",
        "¿Dónde puedo revisar los trámites para egresar?",
        "¿Qué documentos necesito para un trámite escolar?",
        "¿Cómo puedo solicitar documentos oficiales de mis estudios?",
        "¿Con quién puedo revisar mi expediente académico?",
        "Necesito orientación sobre un trámite de servicios escolares.",
        "¿Dónde puedo consultar las fechas de reinscripción?",
        "¿Cómo puedo comunicarme con servicios escolares?"
    ],

    "servicios_estudiantiles": [
        "¿Qué servicios ofrece la UPQ a sus estudiantes?",
        "¿La universidad cuenta con apoyo para los alumnos?",
        "¿Dónde puedo recibir orientación estudiantil?",
        "¿Existen actividades deportivas para estudiantes?",
        "¿La UPQ organiza actividades culturales?",
        "¿Qué apoyos están disponibles para la comunidad estudiantil?",
        "¿Hay actividades extracurriculares en la universidad?",
        "¿Dónde puedo consultar los servicios para alumnos?",
        "¿La universidad ofrece orientación psicológica?",
        "¿Existen programas de bienestar estudiantil?",
        "¿Cómo puedo participar en actividades universitarias?",
        "¿Hay talleres para los estudiantes?",
        "¿Dónde puedo solicitar apoyo si tengo un problema escolar?",
        "¿La universidad cuenta con instalaciones deportivas?",
        "¿Qué actividades puedo realizar fuera de mis clases?",
        "¿Cómo puedo conocer los eventos para estudiantes?",
        "¿Hay programas de apoyo para la comunidad universitaria?",
        "¿A quién puedo acudir para recibir orientación?",
        "¿La UPQ tiene actividades para integrar a los alumnos?",
        "Quiero conocer los servicios disponibles para estudiantes."
    ],

    "bolsa_trabajo": [
        "¿La UPQ cuenta con bolsa de trabajo?",
        "¿Dónde puedo consultar ofertas de empleo para egresados?",
        "¿La universidad publica vacantes para estudiantes?",
        "¿Cómo puedo encontrar oportunidades laborales por medio de la UPQ?",
        "¿Existen programas para conseguir prácticas profesionales?",
        "¿Dónde puedo solicitar orientación para buscar trabajo?",
        "¿La universidad tiene vinculación con empresas?",
        "¿Cómo puedo conocer las vacantes disponibles?",
        "¿Hay oportunidades de empleo para recién egresados?",
        "¿La UPQ organiza eventos de reclutamiento?",
        "¿Dónde puedo recibir apoyo para elaborar mi currículum?",
        "¿Existen ferias de empleo en la universidad?",
        "¿Cómo puedo participar en actividades de vinculación laboral?",
        "¿La universidad comparte ofertas de prácticas?",
        "¿Puedo recibir orientación para una entrevista de trabajo?",
        "¿Dónde encuentro información sobre empleabilidad?",
        "¿Hay convenios con empresas para contratar egresados?",
        "¿Cómo puedo conocer las oportunidades profesionales?",
        "¿La UPQ ayuda a sus alumnos a encontrar empleo?",
        "Quiero información sobre la bolsa de trabajo universitaria."
    ],

    "contacto": [
        "¿Cómo puedo comunicarme con la UPQ?",
        "¿Cuál es la página oficial de la universidad?",
        "¿Dónde puedo encontrar los datos de contacto?",
        "Necesito comunicarme con alguien de la universidad.",
        "¿Cómo puedo enviar una consulta a la UPQ?",
        "¿Dónde puedo encontrar información institucional?",
        "¿La universidad tiene redes sociales oficiales?",
        "¿Cómo puedo contactar al área de admisiones?",
        "¿Dónde puedo consultar los medios de atención?",
        "Quiero comunicarme con servicios escolares.",
        "¿Cómo puedo solicitar información por internet?",
        "¿Dónde puedo encontrar el directorio institucional?",
        "¿Cómo puedo hacer llegar una duda a la universidad?",
        "¿Hay algún medio oficial para realizar consultas?",
        "¿Dónde puedo encontrar las noticias de la UPQ?",
        "¿Cómo puedo localizar las diferentes áreas de la universidad?",
        "Necesito saber a qué departamento debo dirigirme.",
        "¿Dónde puedo consultar los avisos oficiales?",
        "¿Cómo puedo contactar a la universidad para pedir informes?",
        "Quiero conocer los canales oficiales de comunicación."
    ]
}

# Respuestas institucionales
respuestas = {
    "posgrado": "Para conocer la oferta vigente de posgrados, sus requisitos y convocatorias, consulta el sitio oficial de la Universidad Politécnica de Querétaro: https://www.upq.mx",

    "movilidad": "Para conocer los programas, convenios y convocatorias de movilidad estudiantil, consulta los medios oficiales de la UPQ: https://www.upq.mx",

    "biblioteca": "Para obtener información sobre los recursos, servicios, catálogo y horarios de la biblioteca, consulta los canales oficiales de la UPQ: https://www.upq.mx",

    "prestamos": "Las condiciones, plazos y procedimientos de préstamo pueden variar. Consulta directamente los servicios de biblioteca de la UPQ para conocer las reglas vigentes: https://www.upq.mx",

    "control_escolar": "Para realizar trámites académicos, solicitar documentos o consultar tu situación escolar, revisa la información de Servicios Escolares en el sitio oficial: https://www.upq.mx",

    "servicios_estudiantiles": "La UPQ cuenta con áreas y actividades dirigidas a su comunidad estudiantil. Consulta los servicios disponibles y sus medios de atención en: https://www.upq.mx",

    "bolsa_trabajo": "Para conocer oportunidades laborales, prácticas profesionales y actividades de vinculación con empresas, consulta la información institucional de la UPQ: https://www.upq.mx",

    "contacto": "Puedes consultar los medios oficiales de contacto, directorios, avisos y datos institucionales de la Universidad Politécnica de Querétaro en: https://www.upq.mx"
}

# Verificar que el archivo exista
if not ruta.exists():
    raise FileNotFoundError("No se encontró datos/dataset_upq_v2.csv")

# Cargar las primeras 80 preguntas
df = pd.read_csv(ruta, encoding="utf-8-sig")

# Verificar las columnas
columnas = ["texto", "intencion", "respuesta"]
if not all(columna in df.columns for columna in columnas):
    raise ValueError("El CSV no contiene las columnas requeridas.")

# Crear las nuevas filas sin repetir categorías existentes
nuevas_filas = []

for intencion, lista_preguntas in preguntas.items():

    if intencion in df["intencion"].unique():
        print(f"La intención {intencion} ya existe. Se omitirá.")
        continue

    if len(lista_preguntas) != 20:
        raise ValueError(f"La intención {intencion} no tiene exactamente 20 preguntas.")

    for pregunta in lista_preguntas:
        nuevas_filas.append({
            "texto": pregunta,
            "intencion": intencion,
            "respuesta": respuestas[intencion]
        })

# Agregar las preguntas al dataset
df_nuevo = pd.concat(
    [df, pd.DataFrame(nuevas_filas)],
    ignore_index=True
)

# Guardar el archivo actualizado
df_nuevo.to_csv(ruta, index=False, encoding="utf-8-sig")

# Mostrar resultados
print("\nDATASET ACTUALIZADO")
print("--------------------")
print("Total de preguntas:", len(df_nuevo))

print("\nPreguntas por intención:")
print(df_nuevo["intencion"].value_counts().sort_index())

print("\nValores faltantes:")
print(df_nuevo[columnas].isnull().sum())

print("\nArchivo guardado en:", ruta)
