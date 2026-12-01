
import pandas as pd
import re
import unicodedata
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

entrada = BASE_DIR / "datos" / "dataset_upq_v3.csv"
salida = BASE_DIR / "datos" / "dataset_upq_v4.csv"

# CARGAR DATASET ANTERIOR

df = pd.read_csv(entrada, encoding="utf-8-sig")

df = df[["texto", "intencion"]].copy()

# NORMALIZACION DE TEXTO

def normalizar(texto):
    texto = str(texto).lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(
        c for c in texto
        if not unicodedata.combining(c)
    )
    texto = re.sub(r"[^\w\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto)

    return texto.strip()


# AMPLIACION DE PREGUNTAS

preguntas = {

    "admisiones": [
        "como entro a la upq",
        "quiero entrar a la uni",
        "cuando abren convocatoria",
        "como le hago para ingresar",
        "que necesito para entrar",
        "cuando es el examen de admision",
        "todavia puedo entrar?",
        "como saco mi ficha de ingreso",
        "cuando aceptan nuevos alumnos",
        "quiero estudiar en la poli",
        "ya termine la prepa y quiero entrar",
        "cuando empiezan las admisiones",
        "que piden para ingresar",
        "hay examen para entrar",
        "como consigo un lugar en la upq"
    ],

    "preregistro": [
        "donde me preregistro",
        "pasa link del preregistro",
        "como hago mi registro de aspirante",
        "no encuentro el preregistro",
        "donde lleno mis datos de aspirante",
        "como me pre registro",
        "pagina para registrarme como aspirante",
        "necesito hacer mi registro inicial",
        "link para registrar aspirantes",
        "donde esta el formulario de ingreso"
    ],

    "carreras": [
        "q carreras hay",
        "que ingenierias tienen",
        "que puedo estudiar ahi",
        "tienen carrera de sistemas",
        "hay ingenieria automotriz",
        "cuantas carreras ofrecen",
        "tienen alguna carrera de programacion",
        "que licenciaturas hay",
        "donde veo las materias de mi carrera",
        "quiero ver los mapas curriculares",
        "que ingenieria me conviene estudiar",
        "cuanto dura cada carrera",
        "tienen ingenieria en tecnologias",
        "oferta educativa upq",
        "planes de estudio de las ingenierias"
    ],

    "equivalencias": [
        "me puedo cambiar de universidad",
        "me revalidan materias",
        "ya curse materias en otra uni",
        "puedo cambiarme sin perder materias",
        "como hago una equivalencia",
        "me cuentan las materias que ya pase",
        "vengo de otra universidad",
        "quiero validar mis creditos",
        "puedo continuar mi carrera aqui",
        "como transfiero mis estudios"
    ],

    "movilidad": [
        "quiero irme de intercambio",
        "puedo estudiar en otro pais",
        "hay intercambios internacionales",
        "me quiero ir al extranjero",
        "como me voy de intercambio",
        "puedo estudiar fuera de mexico",
        "con que universidades tienen convenio",
        "quiero estudiar un tiempo en otro pais",
        "hay movilidad internacional",
        "como solicito un intercambio",
        "puedo estudiar en europa",
        "hay intercambios para ingenierias",
        "que paises tienen para intercambio",
        "quiero estudiar temporalmente fuera",
        "hay convenios para estudiar en el extranjero",
        "como aplico a movilidad academica",
        "intercambios para alumnos",
        "me interesa una estancia internacional",
        "puedo estudiar en otra universidad y regresar",
        "requisitos para salir de intercambio"
    ],

    "posgrado": [
        "hay maestrias",
        "que maestrias tienen",
        "quiero estudiar un doctorado",
        "que puedo estudiar despues de titularme",
        "hay posgrados en la upq",
        "como entro a una maestria",
        "cuando abren convocatoria de posgrado",
        "cuanto dura una maestria",
        "que estudios de posgrado ofrecen",
        "tienen especializaciones"
    ],

    "biblioteca": [
        "donde esta la biblioteca",
        "a que hora abre la biblio",
        "donde busco libros",
        "tienen biblioteca digital",
        "como veo el catalogo",
        "hay computadoras en biblioteca",
        "puedo estudiar en la biblio",
        "donde encuentro libros de sistemas",
        "horario de la biblioteca",
        "hay libros electronicos"
    ],

    "prestamos": [
        "como saco un libro",
        "me puedo llevar un libro a casa",
        "cuantos libros puedo sacar",
        "cuando tengo que devolver el libro",
        "perdi un libro de la biblioteca",
        "entregue tarde un libro",
        "como renuevo un libro prestado",
        "necesito credencial para sacar libros",
        "puedo pedir otro libro prestado",
        "cuantos dias me prestan un libro"
    ],

    "control_escolar": [
        "como saco una constancia",
        "donde veo mis califs",
        "necesito mi historial academico",
        "como me doy de baja",
        "donde saco mi certificado",
        "tengo mal una calificacion",
        "quiero corregir mis datos escolares",
        "necesito comprobar que soy alumno",
        "donde veo mi avance academico",
        "como consigo mi kardex"
    ],

    "servicios_estudiantiles": [
        "hay apoyo para estudiantes",
        "que servicios tienen para alumnos",
        "donde puedo pedir ayuda",
        "hay actividades extracurriculares",
        "que talleres tienen",
        "necesito orientacion estudiantil",
        "hay eventos para alumnos",
        "que apoyos ofrece la universidad",
        "quiero participar en actividades",
        "servicios para la comunidad estudiantil"
    ],

    "bolsa_trabajo": [
        "donde busco chamba",
        "hay vacantes para alumnos",
        "quiero conseguir trabajo",
        "donde veo ofertas laborales",
        "la uni me ayuda a conseguir empleo",
        "hay ferias de empleo",
        "busco trabajo de programador",
        "hay trabajos para egresados",
        "que empresas contratan alumnos",
        "donde esta la bolsa de trabajo"
    ],

    "contacto": [
        "cual es el telefono de la upq",
        "donde queda la uni",
        "pasa la pagina oficial",
        "cual es su correo",
        "como contacto a la universidad",
        "donde estan ubicados",
        "tienen numero de telefono",
        "cuales son sus redes sociales",
        "donde veo el directorio",
        "direccion de la upq"
    ],

    # NUEVAS CATEGORIAS

    "becas": [
        "hay becas",
        "como saco una beca",
        "que becas ofrecen",
        "necesito apoyo economico",
        "hay becas por promedio",
        "como solicito una beca",
        "cuando abren las becas",
        "requisitos para obtener una beca",
        "puedo renovar mi beca",
        "donde consulto las convocatorias de becas",
        "perdi mi beca",
        "hay descuentos para alumnos",
        "becas para nuevo ingreso",
        "puedo solicitar apoyo financiero",
        "que promedio necesito para una beca",
        "donde entrego documentos para mi beca",
        "cuando publican resultados de becas",
        "hay becas deportivas",
        "quiero solicitar una beca academica",
        "quien se encarga de las becas"
    ],

    "costos_pagos": [
        "cuanto cuesta estudiar en la upq",
        "cuanto cuesta la ficha",
        "cuanto cobran de colegiatura",
        "cuanto tengo que pagar",
        "donde pago mi inscripcion",
        "como hago el pago",
        "cuanto cuesta el cuatrimestre",
        "hay pagos en linea",
        "necesito mi referencia de pago",
        "no aparece mi pago",
        "cuanto cuesta el examen de ingreso",
        "como genero una ficha de pago",
        "donde consulto mis adeudos",
        "cuanto debo de colegiatura",
        "puedo pagar en el banco",
        "cuando vence mi pago",
        "como descargo mi comprobante de pago",
        "cuales son las cuotas escolares",
        "hay recargos por pagar tarde",
        "cuanto cuesta la reinscripcion"
    ],

    "recuperacion_contrasena": [
        "olvide mi contraseña",
        "no puedo entrar a mi cuenta",
        "como recupero mi contraseña",
        "no recuerdo mi password",
        "perdi mi clave",
        "no puedo iniciar sesion",
        "como restablezco mi contraseña",
        "mi cuenta esta bloqueada",
        "olvide mi contraseña del sistema integral",
        "donde cambio mi contraseña",
        "necesito recuperar mi acceso",
        "no me deja entrar al portal",
        "olvide mis credenciales",
        "como recupero mi cuenta de alumno",
        "mi contraseña no funciona",
        "no recuerdo mi clave de acceso",
        "quiero restablecer mi acceso",
        "link para recuperar contraseña",
        "tengo problemas con mi password",
        "como recupero mi usuario institucional"
    ],

    "reinscripciones": [
        "cuando son las reinscripciones",
        "como me reinscribo",
        "donde hago mi reinscripcion",
        "que necesito para reinscribirme",
        "no pude realizar mi reinscripcion",
        "cuando puedo inscribir mis materias",
        "como elijo mis materias",
        "se me paso la reinscripcion",
        "donde consulto el proceso de reinscripcion",
        "quiero inscribirme al siguiente cuatrimestre",
        "cuando inicia el registro de materias",
        "como hago mi carga academica",
        "no aparecen mis materias para inscribir",
        "requisitos para reinscribirme",
        "cuando cierra la reinscripcion",
        "puedo hacer una reinscripcion tardia",
        "como selecciono mis asignaturas",
        "donde registro mis materias",
        "problemas con mi reinscripcion",
        "como paso al siguiente cuatrimestre"
    ],

    "titulacion": [
        "como me titulo",
        "que necesito para titularme",
        "cuanto tarda el titulo",
        "donde solicito mi titulo",
        "cuales son las opciones de titulacion",
        "necesito mi titulo profesional",
        "como inicio mi tramite de titulacion",
        "que documentos piden para titularse",
        "ya termine la carrera y quiero titularme",
        "donde recojo mi titulo",
        "como obtengo mi cedula profesional",
        "que requisitos de titulacion existen",
        "cuando entregan los titulos",
        "hay ceremonia de graduacion",
        "quiero conocer el proceso de titulacion",
        "como consulto el estado de mi titulo",
        "que debo hacer para graduarme",
        "me falta el tramite de titulacion",
        "donde entrego mis documentos de titulacion",
        "quien atiende los tramites de titulacion"
    ],

    "calendario_escolar": [
        "cuando empiezan las clases",
        "cuando salimos de vacaciones",
        "cuando termina el cuatrimestre",
        "hay clases mañana",
        "cuando regresamos a clases",
        "donde veo el calendario escolar",
        "cuando inicia el siguiente periodo",
        "que dias no hay clases",
        "cuando son los examenes",
        "cuando empiezan las vacaciones",
        "calendario academico de la upq",
        "cuando acaba el periodo escolar",
        "hay suspension de clases",
        "cuales son los dias festivos",
        "cuando empieza el nuevo cuatrimestre",
        "donde consulto las fechas escolares",
        "cuando son los periodos de evaluacion",
        "cuando inicia el ciclo escolar",
        "cuando terminan las clases",
        "necesito el calendario de actividades"
    ],

    "egresados": [
        "como me registro como egresado",
        "donde esta el portal de egresados",
        "ya termine mi carrera",
        "hay servicios para exalumnos",
        "quiero actualizar mis datos de egresado",
        "como ingreso al sistema de egresados",
        "que beneficios tienen los egresados",
        "donde registro mis datos como egresado",
        "hay eventos para exalumnos",
        "como contacto al area de egresados",
        "existe una comunidad de egresados",
        "necesito entrar al portal de egresados",
        "como actualizo mi informacion de egresado",
        "hay seguimiento de egresados",
        "donde consulto los servicios de egresados",
        "quiero registrarme como exalumno",
        "link del registro de egresados",
        "como participo en eventos de egresados",
        "tengo dudas sobre mi registro de egresado",
        "informacion para antiguos alumnos"
    ],

    "saludo": [
        "hola",
        "buenos dias",
        "buenas tardes",
        "buenas noches",
        "que tal",
        "hey",
        "holaaa",
        "que onda",
        "hola chatbot",
        "buen dia",
        "saludos",
        "holi",
        "buenas",
        "hola como estas",
        "que hay",
        "hola asistente",
        "muy buenas",
        "hello",
        "hi",
        "ey"
    ],

    "despedida": [
        "adios",
        "hasta luego",
        "nos vemos",
        "gracias adios",
        "hasta pronto",
        "bye",
        "me despido",
        "nos vemos despues",
        "hasta mañana",
        "eso seria todo",
        "muchas gracias",
        "gracias por ayudarme",
        "te agradezco",
        "ya no tengo dudas",
        "perfecto gracias",
        "sale gracias",
        "gracias por la informacion",
        "nos vemos luego",
        "todo bien gracias",
        "muchas gracias por tu ayuda"
    ],

    "fuera_contexto": [
        "como hago una pizza",
        "cuanto mide la luna",
        "quien gano el mundial",
        "recomiendame videojuegos",
        "como cocinar arroz",
        "que pelicula puedo ver",
        "cuanto cuesta un coche",
        "dime un chiste",
        "como hacer ejercicio",
        "quien invento el telefono",
        "cual es el mejor procesador",
        "que celular me recomiendas",
        "como cuidar un perro",
        "quiero comprar una television",
        "que tiempo hace en japon",
        "como preparar cafe",
        "recomiendame una cancion",
        "quien es el hombre araña",
        "como instalar minecraft",
        "cuantos planetas existen",
        "quiero aprender a cocinar",
        "que es un dinosaurio",
        "cuanto cuesta una casa",
        "donde puedo comprar ropa",
        "recomiendame una serie",
        "dime una receta de cocina",
        "como funciona un motor",
        "quien descubrio america",
        "como cuidar una planta",
        "cual es el animal mas rapido",
        "hay prestamos bancarios",
        "donde compro libros de cocina",
        "cuanto cuesta un boleto de avion",
        "como recupero mi contraseña de facebook",
        "quiero inscribirme a un gimnasio",
        "asdfghjkl",
        "xyzabc",
        "123456",
        "no se que escribir",
        "cuanto es dos mas dos"
    ]
}


# REVISAR ETIQUETAS ANTERIORES

ajustes = {
    "¿Dónde puedo solicitar información sobre reinscripciones?":
        "reinscripciones",

    "¿Dónde puedo consultar las fechas de reinscripción?":
        "reinscripciones",

    "¿Dónde consulto los procedimientos de reinscripción?":
        "reinscripciones",

    "¿Dónde puedo informarme sobre becas y apoyos para alumnos?":
        "becas"
}

ajustes = {
    normalizar(texto): intencion
    for texto, intencion in ajustes.items()
}

for indice, fila in df.iterrows():

    clave = normalizar(fila["texto"])

    if clave in ajustes:
        df.at[indice, "intencion"] = ajustes[clave]


# AGREGAR PREGUNTAS NUEVAS

registros = []

for intencion, lista in preguntas.items():

    for texto in lista:

        registros.append({
            "texto": texto,
            "intencion": intencion
        })


df_nuevas = pd.DataFrame(registros)

df_final = pd.concat(
    [df, df_nuevas],
    ignore_index=True
)


# LIMPIAR DATOS

df_final = df_final.dropna(
    subset=["texto", "intencion"]
)

df_final["texto"] = df_final["texto"].str.strip()

df_final["intencion"] = (
    df_final["intencion"].str.strip()
)

df_final["normalizado"] = (
    df_final["texto"].apply(normalizar)
)

df_final = df_final[
    df_final["normalizado"] != ""
].copy()


# DETECTAR ETIQUETAS CONTRADICTORIAS

conflictos = (
    df_final.groupby("normalizado")["intencion"]
    .nunique()
)

conflictos = conflictos[conflictos > 1]

if not conflictos.empty:

    print("\nPREGUNTAS CON ETIQUETAS CONTRADICTORIAS:")

    print(
        df_final[
            df_final["normalizado"].isin(conflictos.index)
        ][["texto", "intencion"]]
    )

    raise ValueError(
        "Existen preguntas con diferentes intenciones."
    )


# ELIMINAR DUPLICADOS

df_final = df_final.drop_duplicates(
    subset=["normalizado"],
    keep="first"
)

df_final = df_final.drop(
    columns=["normalizado"]
)


# MEZCLAR LOS REGISTROS

df_final = df_final.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)


# GUARDAR NUEVO DATASET

salida.parent.mkdir(
    parents=True,
    exist_ok=True
)

df_final.to_csv(
    salida,
    index=False,
    encoding="utf-8-sig"
)


# MOSTRAR RESULTADOS

print("\n================================")
print("DATASET UPQ V4 GENERADO")
print("================================")

print("Preguntas originales:", len(df))
print("Preguntas finales:", len(df_final))
print("Categorias:", df_final["intencion"].nunique())

print("\nPREGUNTAS POR CATEGORIA:\n")
print(
    df_final["intencion"]
    .value_counts()
    .sort_index()
    .to_string()
)

print("\nVALORES NULOS:\n")
print(df_final.isnull().sum())

print("\nArchivo guardado en:")
print(salida)

print("\nPROCESO FINALIZADO")
