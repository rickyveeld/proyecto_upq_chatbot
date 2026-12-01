from pathlib import Path
import pandas as pd
import re

# Ejecuta este archivo desde la carpeta principal del proyecto.
entrada = Path("datos/dataset_upq_v2.csv")
salida = Path("datos/dataset_upq_v3.csv")

if not entrada.exists():
    raise FileNotFoundError(
        f"No se encontró {entrada}. Guarda este script en la carpeta principal "
        "del proyecto_upq_chatbot y verifica que exista datos/dataset_upq_v2.csv."
    )

df = pd.read_csv(entrada, encoding="utf-8-sig")

requeridas = {"texto", "intencion", "respuesta"}
if not requeridas.issubset(df.columns):
    raise ValueError("El CSV debe contener las columnas texto, intencion y respuesta.")

# Preguntas nuevas redactadas con distintas formas de expresión.
# Se conserva la respuesta oficial que ya está asociada a cada intención.
preguntas_nuevas = {
    "admisiones": [
        "Quiero entrar a la UPQ, ¿por dónde comienzo?",
        "¿Qué tengo que hacer para convertirme en estudiante de nuevo ingreso?",
        "¿Dónde consulto la convocatoria para entrar a la universidad?",
        "¿La universidad publica una convocatoria de admisión cada periodo?",
        "Me interesa estudiar en la UPQ, ¿cómo solicito mi ingreso?",
        "¿Qué pasos debo seguir para participar en el proceso de admisión?",
        "¿Cómo puedo saber si todavía está abierto el proceso para ingresar?",
        "¿Dónde encuentro información para aspirantes de nuevo ingreso?",
        "¿Qué necesito revisar antes de iniciar mi solicitud de ingreso?",
        "¿Cómo me entero de las fechas del proceso de admisión?",
        "Estoy por terminar la preparatoria y quiero entrar a la UPQ, ¿qué hago?",
        "¿En qué parte de la página se anuncia el ingreso de nuevos alumnos?",
        "¿Cómo puedo participar en la selección de aspirantes?",
        "¿Dónde se explica el procedimiento para ingresar a la UPQ?",
        "Quiero solicitar un lugar en la universidad, ¿qué proceso corresponde?",
        "¿La UPQ tiene información para quienes todavía no son alumnos?",
        "¿Cómo reviso los requisitos para ser aspirante?",
        "¿Dónde puedo consultar las etapas para ingresar a la universidad?",
        "¿Qué debo hacer si quiero comenzar una carrera en la UPQ?",
        "¿Cómo se inicia el trámite de admisión para nuevo ingreso?"
    ],
    "preregistro": [
        "¿En qué página hago mi preregistro?",
        "Necesito llenar mis datos antes de presentar el proceso de ingreso, ¿dónde?",
        "¿Cómo inicio el registro previo de aspirante?",
        "¿Dónde está el formulario para preregistrarme?",
        "¿El preregistro se realiza por internet?",
        "¿Qué enlace debo abrir para capturar mis datos como aspirante?",
        "Quiero generar mi registro inicial, ¿qué sitio utilizo?",
        "¿Cómo guardo mis datos en el sistema de aspirantes?",
        "¿Dónde puedo comenzar la captura de información para mi solicitud?",
        "¿Qué hago para completar el preregistro en línea?",
        "¿Hay un portal específico para el preregistro de la UPQ?",
        "¿Cómo accedo al sistema donde se registran los aspirantes?",
        "¿En qué apartado ingreso mis datos personales para el preregistro?",
        "No encuentro el formulario de registro inicial, ¿dónde lo busco?",
        "¿Puedo hacer el preregistro desde mi computadora?",
        "¿Qué plataforma utiliza la universidad para el registro de aspirantes?",
        "¿Dónde comienzo a llenar la solicitud preliminar?",
        "¿Cómo obtengo acceso al formulario de preregistro?",
        "¿Cuál es el primer paso para registrar mis datos como aspirante?",
        "Busco el enlace para iniciar mi preregistro, ¿dónde está?"
    ],
    "carreras": [
        "¿Qué programas de ingeniería puedo estudiar en la UPQ?",
        "Quiero conocer la oferta educativa de la universidad.",
        "¿Dónde puedo revisar todas las carreras disponibles?",
        "¿Qué licenciaturas o ingenierías ofrece la UPQ?",
        "¿La universidad cuenta con carreras relacionadas con tecnología?",
        "¿Cómo puedo comparar los programas académicos que ofrecen?",
        "¿En qué sección aparecen los planes de estudio de las carreras?",
        "Me interesa saber qué puedo estudiar en esta universidad.",
        "¿Qué opciones académicas hay para elegir?",
        "¿Dónde consulto el perfil de ingreso de cada carrera?",
        "¿Puedo revisar de qué trata cada programa educativo?",
        "¿Qué carreras están disponibles actualmente en la UPQ?",
        "Quiero conocer las materias de una ingeniería, ¿dónde las veo?",
        "¿Dónde encuentro la duración y el mapa curricular de una carrera?",
        "¿Qué alternativas de estudio ofrece la universidad?",
        "¿Cómo sé qué carrera se ajusta a mis intereses?",
        "¿La UPQ tiene programas de ingeniería y licenciatura?",
        "¿Dónde puedo consultar el objetivo de cada programa académico?",
        "¿Qué especialidades profesionales puedo estudiar en la UPQ?",
        "Busco información sobre los planes académicos, ¿en dónde está?"
    ],
    "equivalencias": [
        "Estudié materias en otra universidad, ¿puedo pedir que me las reconozcan?",
        "¿Cómo solicito una equivalencia de asignaturas?",
        "Quiero cambiarme de institución y aprovechar materias cursadas.",
        "¿Dónde consulto el trámite para reconocer estudios anteriores?",
        "¿La UPQ revisa materias aprobadas en otra escuela?",
        "¿Qué procedimiento existe para validar materias de otra universidad?",
        "¿Puedo solicitar que una materia que ya cursé cuente en mi carrera?",
        "¿Cómo se realiza la comparación de contenidos para equivalencias?",
        "Necesito información sobre revalidación o equivalencia de estudios.",
        "¿A qué área debo acudir para preguntar por equivalencias?",
        "¿Qué pasa con las materias que aprobé antes de entrar a la UPQ?",
        "¿Dónde se presenta una solicitud para equivalencia de materias?",
        "¿Puedo continuar mis estudios sin repetir asignaturas ya aprobadas?",
        "¿Cómo revisan si una materia de otra institución es equivalente?",
        "¿Qué documentos se consultan para reconocer estudios previos?",
        "Quiero transferir créditos de otra escuela, ¿qué trámite debo revisar?",
        "¿Existe un proceso para acreditar materias cursadas fuera de la UPQ?",
        "¿Cómo pregunto si mi historial académico puede ser reconocido?",
        "¿Dónde encuentro orientación sobre reconocimiento de asignaturas?",
        "Me cambié de universidad y quiero validar materias, ¿qué hago?"
    ],
    "posgrado": [
        "¿La UPQ cuenta con programas para estudiar después de la licenciatura?",
        "Quiero continuar mis estudios con un posgrado, ¿qué opciones hay?",
        "¿Dónde reviso la oferta de maestrías de la universidad?",
        "¿Qué programas de educación avanzada ofrece la UPQ?",
        "¿Hay información sobre estudios de maestría?",
        "¿Cómo puedo conocer los programas de posgrado disponibles?",
        "Busco opciones para especializarme después de terminar mi carrera.",
        "¿Dónde publican las convocatorias de posgrado?",
        "¿Qué requisitos suelen solicitar para ingresar a un posgrado?",
        "¿La universidad ofrece formación académica de nivel maestría?",
        "¿En qué apartado encuentro información para aspirantes de posgrado?",
        "Quiero estudiar una maestría en la UPQ, ¿dónde me informo?",
        "¿Qué alternativas existen para seguir estudiando después de titularme?",
        "¿Dónde consulto el plan de estudios de un programa de posgrado?",
        "¿Cómo puedo preguntar por la próxima convocatoria de maestría?",
        "¿Qué programas de especialización académica están disponibles?",
        "¿La UPQ tiene estudios de nivel superior a licenciatura?",
        "Necesito conocer la duración de los programas de posgrado.",
        "¿Dónde encuentro información sobre investigación y posgrado?",
        "¿Qué opciones de formación de posgrado puedo consultar?"
    ],
    "movilidad": [
        "¿Puedo cursar un semestre en otra universidad mediante la UPQ?",
        "Quiero participar en un intercambio académico, ¿dónde pregunto?",
        "¿Cómo funciona la movilidad estudiantil?",
        "¿La universidad tiene convenios para estudiar en otra institución?",
        "¿Dónde consulto las oportunidades de intercambio?",
        "Me gustaría estudiar temporalmente en otra universidad.",
        "¿Qué debo hacer para solicitar movilidad académica?",
        "¿Hay programas para tomar materias en una institución diferente?",
        "¿Cómo puedo conocer las convocatorias de intercambio estudiantil?",
        "¿La UPQ permite realizar una estancia académica fuera de México?",
        "¿Dónde encuentro información sobre universidades asociadas?",
        "Quiero vivir una experiencia académica en otra institución, ¿cómo participo?",
        "¿Qué requisitos debo revisar para solicitar un intercambio?",
        "¿Existe movilidad nacional para los estudiantes?",
        "¿Con quién puedo orientarme sobre una estancia en otra universidad?",
        "¿Cómo se solicita participar en un programa de movilidad?",
        "¿Puedo estudiar un periodo en una universidad con convenio?",
        "¿Dónde publican las oportunidades de movilidad internacional?",
        "¿Qué opciones de intercambio hay para alumnos de la UPQ?",
        "Busco información de estancias académicas en otras universidades."
    ],
    "biblioteca": [
        "¿Dónde se encuentra la biblioteca de la UPQ?",
        "Necesito consultar el catálogo bibliográfico, ¿dónde lo encuentro?",
        "¿Qué recursos de consulta ofrece la biblioteca?",
        "¿La universidad tiene biblioteca para sus estudiantes?",
        "¿Dónde puedo buscar libros por título o autor?",
        "¿Cómo localizo un libro dentro del catálogo de la biblioteca?",
        "¿La biblioteca cuenta con recursos digitales?",
        "¿Dónde consulto las colecciones disponibles?",
        "Quiero investigar qué libros tiene la universidad.",
        "¿Cómo puedo acceder a los recursos bibliográficos?",
        "¿Qué servicios de consulta ofrece la biblioteca?",
        "¿Dónde reviso el horario de atención de la biblioteca?",
        "¿Hay bases de datos académicas disponibles para alumnos?",
        "¿Cómo encuentro material de investigación en la biblioteca?",
        "¿Puedo consultar revistas y publicaciones académicas?",
        "¿Dónde está el catálogo de libros de la universidad?",
        "Necesito encontrar bibliografía para una tarea, ¿qué recurso uso?",
        "¿Qué materiales de estudio puedo consultar en biblioteca?",
        "¿La biblioteca ofrece acceso a libros electrónicos?",
        "Busco información sobre los servicios bibliotecarios de la UPQ."
    ],
    "prestamos": [
        "¿Cómo puedo llevarme un libro de la biblioteca a casa?",
        "Quiero pedir prestado un libro, ¿cuál es el procedimiento?",
        "¿Dónde consulto las reglas para préstamo de libros?",
        "¿Cuánto tiempo puedo conservar un libro prestado?",
        "¿Cómo renuevo el préstamo de un libro?",
        "¿Qué necesito para solicitar un préstamo bibliotecario?",
        "¿Puedo reservar un libro que está prestado?",
        "¿Cómo devuelvo un libro que saqué de la biblioteca?",
        "¿Dónde reviso la fecha límite para entregar un libro?",
        "¿Qué sucede si entrego tarde un libro prestado?",
        "¿Cómo sé si un ejemplar está disponible para préstamo?",
        "¿Puedo solicitar varios libros en préstamo?",
        "¿Cuál es el proceso para extender la fecha de devolución?",
        "¿Cómo consulto mis préstamos activos de biblioteca?",
        "Necesito devolver un ejemplar, ¿dónde hago la entrega?",
        "¿Qué identificación necesito para sacar libros?",
        "¿Se pueden prestar materiales bibliográficos a domicilio?",
        "¿Cómo solicito la renovación de un préstamo?",
        "¿Dónde me informan sobre las condiciones de devolución?",
        "Quiero saber si puedo pedir un libro por unos días."
    ],
    "control_escolar": [
        "¿Dónde puedo consultar mi historial académico?",
        "Necesito información sobre constancias de estudios.",
        "¿Cómo solicito un certificado de estudios?",
        "¿Qué oficina atiende los trámites escolares de los alumnos?",
        "¿Dónde reviso mi situación académica?",
        "¿Cómo puedo pedir una constancia de inscripción?",
        "¿A quién pregunto sobre documentos escolares oficiales?",
        "¿Dónde se tramita una baja académica?",
        "Necesito orientación sobre mi expediente escolar.",
        "¿Cómo solicito un documento que compruebe que soy estudiante?",
        "¿Dónde puedo revisar mis calificaciones oficiales?",
        "¿Qué área lleva los registros académicos de los alumnos?",
        "¿Cómo puedo corregir un dato de mi expediente escolar?",
        "¿Dónde consulto los procedimientos de reinscripción?",
        "¿Qué trámite debo hacer para solicitar una baja temporal?",
        "¿Cómo obtengo una constancia para un trámite externo?",
        "¿Quién puede orientarme sobre mi historial de materias?",
        "¿Dónde se atienden los trámites de documentación escolar?",
        "Necesito información sobre mi estatus como alumno.",
        "¿Cómo puedo solicitar documentos de mi trayectoria académica?"
    ],
    "servicios_estudiantiles": [
        "¿Qué apoyos ofrece la universidad para la vida estudiantil?",
        "¿Dónde puedo recibir orientación si tengo una dificultad como alumno?",
        "¿La UPQ cuenta con actividades para estudiantes?",
        "¿Qué servicios de acompañamiento están disponibles para alumnos?",
        "¿Dónde pregunto por actividades deportivas y culturales?",
        "¿Hay apoyo u orientación para el bienestar de los estudiantes?",
        "¿Qué programas ayudan a los alumnos durante su carrera?",
        "¿Dónde encuentro información sobre servicios de apoyo estudiantil?",
        "¿La universidad organiza actividades extracurriculares?",
        "¿Qué opciones de atención existen para la comunidad estudiantil?",
        "¿Dónde puedo informarme sobre becas y apoyos para alumnos?",
        "¿Hay actividades de integración para estudiantes de nuevo ingreso?",
        "¿Qué servicios complementarios ofrece la universidad a sus alumnos?",
        "¿Dónde puedo pedir orientación sobre mi vida universitaria?",
        "¿La UPQ tiene programas de bienestar estudiantil?",
        "¿Qué actividades puedo realizar además de tomar clases?",
        "¿Dónde consulto los apoyos disponibles para la comunidad estudiantil?",
        "¿Existe algún área que atienda necesidades de los alumnos?",
        "Quiero conocer los programas de apoyo para estudiantes.",
        "¿Qué recursos ofrece la universidad para acompañar a sus alumnos?"
    ],
    "bolsa_trabajo": [
        "¿Dónde puedo encontrar vacantes para trabajar al terminar mi carrera?",
        "¿La UPQ publica ofertas de empleo para sus egresados?",
        "Quiero buscar trabajo, ¿la universidad tiene bolsa de empleo?",
        "¿Dónde consulto oportunidades laborales relacionadas con mi carrera?",
        "¿Hay empresas que publiquen vacantes para estudiantes de la UPQ?",
        "¿Cómo puedo enterarme de ofertas de trabajo?",
        "¿Dónde se anuncian las oportunidades de empleo para egresados?",
        "Busco prácticas profesionales o empleo, ¿qué recurso puedo consultar?",
        "¿La universidad ayuda a conectar egresados con empresas?",
        "¿Dónde reviso las vacantes disponibles?",
        "¿Cómo puedo acceder a la bolsa de trabajo universitaria?",
        "¿Hay orientación para incorporarme al mercado laboral?",
        "¿Dónde encuentro anuncios de empresas que buscan profesionistas?",
        "Quiero conocer las oportunidades de empleo para mi perfil.",
        "¿La UPQ comparte convocatorias de reclutamiento?",
        "¿Cómo me entero de ferias de empleo organizadas por la universidad?",
        "¿Existe un servicio para vincular alumnos con empleadores?",
        "¿Dónde puedo consultar ofertas laborales para recién egresados?",
        "¿Qué opciones tengo para buscar empleo desde la universidad?",
        "Necesito información sobre vinculación laboral y vacantes."
    ],
    "contacto": [
        "¿Cuál es el sitio oficial de la Universidad Politécnica de Querétaro?",
        "¿Dónde encuentro los datos generales de la UPQ?",
        "Necesito comunicarme con la universidad, ¿dónde busco sus medios oficiales?",
        "¿Cuál es la dirección del portal institucional?",
        "¿Dónde están publicados los canales oficiales de contacto?",
        "¿Cómo puedo localizar la página principal de la universidad?",
        "¿Dónde consulto la información institucional de la UPQ?",
        "Busco el teléfono o correo institucional, ¿en qué página aparece?",
        "¿Cómo puedo comunicarme con las oficinas de la universidad?",
        "¿Dónde encuentro la ubicación y los datos de la institución?",
        "¿Cuál es la página web oficial de la universidad?",
        "Necesito saber dónde está ubicada la UPQ.",
        "¿En qué sitio puedo consultar noticias y avisos institucionales?",
        "¿Dónde encuentro información general sobre la universidad?",
        "¿Cómo localizo los medios de atención oficiales de la UPQ?",
        "Quiero visitar el portal de la universidad, ¿cuál es la dirección?",
        "¿Dónde puedo consultar el directorio institucional?",
        "¿Cómo contacto a la Universidad Politécnica de Querétaro?",
        "¿Dónde aparecen los datos de ubicación de la institución?",
        "Busco los medios oficiales para hacer una consulta general."
    ]
}

# Normaliza únicamente para detectar duplicados; conserva el texto original.
def normalizar(texto):
    texto = str(texto).lower()
    texto = re.sub(r"[^\w\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()

intenciones_csv = set(df["intencion"].dropna().unique())
intenciones_nuevas = set(preguntas_nuevas.keys())

if intenciones_csv != intenciones_nuevas:
    faltan = sorted(intenciones_csv - intenciones_nuevas)
    sobran = sorted(intenciones_nuevas - intenciones_csv)
    raise ValueError(
        f"Las intenciones no coinciden. Faltan en el script: {faltan}. "
        f"Sobran en el script: {sobran}."
    )

respuestas = (
    df.dropna(subset=["respuesta"])
      .groupby("intencion")["respuesta"]
      .first()
      .to_dict()
)

existentes = set(df["texto"].dropna().map(normalizar))
filas_nuevas = []
duplicadas = []

for intencion, preguntas in preguntas_nuevas.items():
    for pregunta in preguntas:
        clave = normalizar(pregunta)
        if clave in existentes:
            duplicadas.append(pregunta)
            continue
        filas_nuevas.append({
            "texto": pregunta,
            "intencion": intencion,
            "respuesta": respuestas[intencion]
        })
        existentes.add(clave)

df_nuevo = pd.concat([df, pd.DataFrame(filas_nuevas)], ignore_index=True)
df_nuevo = df_nuevo.drop_duplicates(subset=["texto"], keep="first")
df_nuevo = df_nuevo.dropna(subset=["texto", "intencion", "respuesta"])

salida.parent.mkdir(parents=True, exist_ok=True)
df_nuevo.to_csv(salida, index=False, encoding="utf-8-sig")

print("DATASET V3 CREADO")
print("-----------------")
print("Archivo original:", entrada)
print("Archivo nuevo:", salida)
print("Preguntas originales:", len(df))
print("Preguntas nuevas agregadas:", len(filas_nuevas))
print("Preguntas descartadas por duplicadas:", len(duplicadas))
print("Total de preguntas:", len(df_nuevo))
print("\nPreguntas por intención:")
print(df_nuevo["intencion"].value_counts().sort_index().to_string())
print("\nValores faltantes:")
print(df_nuevo[["texto", "intencion", "respuesta"]].isnull().sum().to_string())
print("\nDuplicados de texto:", df_nuevo["texto"].duplicated().sum())
