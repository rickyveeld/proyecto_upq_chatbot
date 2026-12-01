
import pandas as pd
from pathlib import Path

preguntas = {
    "admisiones": [
        "Quiero entrar a la UPQ, ¿qué tengo que hacer?",
        "Estoy interesado en estudiar en la Politécnica de Querétaro.",
        "¿Cómo puedo convertirme en alumno de la UPQ?",
        "¿Qué debo hacer si quiero ingresar el próximo ciclo?",
        "Me interesa estudiar aquí, ¿cómo inicio el proceso?",
        "¿La universidad realiza procesos de nuevo ingreso?",
        "Soy aspirante, ¿dónde puedo comenzar?",
        "¿Qué pasos debo seguir para ser admitido?",
        "Quiero formar parte de la comunidad universitaria.",
        "¿Cómo se solicita un lugar para estudiar en la UPQ?",
        "¿Dónde puedo revisar las oportunidades de ingreso?",
        "Me gustaría entrar a esta universidad el próximo periodo.",
        "¿Qué tengo que cumplir para ser aceptado en la UPQ?",
        "¿Cómo se lleva a cabo la selección de aspirantes?",
        "¿Dónde puedo revisar el proceso de ingreso?",
        "Estoy pensando en estudiar en la UPQ, ¿qué hago primero?",
        "¿Cómo puedo participar en el proceso de admisión?",
        "Quisiera saber cómo entrar a la universidad.",
        "¿La UPQ tiene lugares para estudiantes de nuevo ingreso?",
        "Necesito orientación para ingresar a la Politécnica."
    ],

    "preregistro": [
        "¿En qué página hago mi preregistro?",
        "Quiero registrarme como aspirante, ¿dónde lo hago?",
        "¿Hay que llenar algún formulario antes de solicitar ingreso?",
        "¿Cómo inicio mi registro en línea?",
        "¿Dónde capturo mis datos para participar en la convocatoria?",
        "No encuentro el formulario para aspirantes.",
        "¿Cómo puedo completar mi preregistro?",
        "¿Qué sitio debo utilizar para registrarme?",
        "¿El registro de aspirantes se hace por internet?",
        "Necesito crear mi registro para entrar a la UPQ.",
        "¿Dónde ingreso mis datos personales como aspirante?",
        "¿Cómo obtengo mi número de registro?",
        "¿Puedo hacer el preregistro desde mi computadora?",
        "¿Qué hago después de llenar el formulario de aspirante?",
        "¿Dónde puedo comenzar mi inscripción como aspirante?",
        "Quiero participar en la convocatoria, ¿cómo me registro?",
        "¿Existe un sistema para registrar nuevos aspirantes?",
        "¿Cómo envío mis datos para el proceso de admisión?",
        "¿Dónde encuentro el acceso al registro de nuevo ingreso?",
        "Tengo dudas sobre el registro inicial para aspirantes."
    ],

    "carreras": [
        "¿Qué carreras puedo estudiar en la UPQ?",
        "Me interesa estudiar una ingeniería, ¿cuáles ofrecen?",
        "¿La universidad tiene la carrera de inteligencia artificial?",
        "¿Qué opciones académicas tiene la Politécnica?",
        "Quiero conocer todas las carreras disponibles.",
        "¿Dónde puedo consultar la oferta educativa?",
        "¿Qué programas académicos imparte la universidad?",
        "¿Tienen alguna carrera relacionada con tecnología?",
        "¿Qué puedo estudiar si me gusta la programación?",
        "¿Hay alguna carrera enfocada en automóviles?",
        "¿La UPQ ofrece estudios relacionados con manufactura?",
        "Me interesa el área administrativa, ¿qué puedo estudiar?",
        "¿Qué programas de ingeniería están disponibles?",
        "¿Dónde veo el plan de estudios de cada carrera?",
        "Quiero comparar las carreras que ofrece la universidad.",
        "¿Qué materias se llevan en las diferentes carreras?",
        "¿La universidad cuenta con programas de licenciatura?",
        "¿Cómo puedo saber de qué trata cada programa educativo?",
        "¿Qué opciones hay para estudiar comercio internacional?",
        "¿Dónde encuentro información de las carreras de la UPQ?"
    ],

    "equivalencias": [
        "Estudié en otra universidad, ¿puedo revalidar materias?",
        "¿Me pueden reconocer asignaturas que ya cursé?",
        "Quiero cambiarme a la UPQ desde otra institución.",
        "¿Cómo solicito una equivalencia de estudios?",
        "¿Puedo continuar mi carrera si vengo de otra universidad?",
        "Ya aprobé algunas materias, ¿tengo que volver a cursarlas?",
        "¿La universidad acepta equivalencias académicas?",
        "¿Qué pasa con mis materias si me cambio de institución?",
        "Quiero transferirme a la UPQ, ¿qué debo consultar?",
        "¿Puedo validar materias de una carrera anterior?",
        "¿Dónde pregunto si mis estudios anteriores son reconocidos?",
        "¿Cómo funciona el reconocimiento de asignaturas?",
        "¿Qué documentos necesito para solicitar equivalencias?",
        "¿Puedo ingresar a un semestre avanzado si ya estudié antes?",
        "¿La UPQ revisa mi historial académico de otra universidad?",
        "¿A quién debo acudir para revisar mis materias aprobadas?",
        "¿Es posible cambiarme de universidad sin empezar desde cero?",
        "¿Cómo saber si una materia que cursé tiene equivalencia?",
        "¿Puedo solicitar reconocimiento de créditos académicos?",
        "Necesito orientación para transferir mis estudios a la UPQ."
    ]
}

respuestas = {
    "admisiones": "Para conocer el proceso de admisión, los requisitos y las fechas vigentes, consulta las convocatorias oficiales de la Universidad Politécnica de Querétaro en https://www.upq.mx.",

    "preregistro": "El procedimiento y el acceso al preregistro se indican en la convocatoria vigente. Consulta las instrucciones oficiales para aspirantes en https://www.upq.mx.",

    "carreras": "La oferta académica puede cambiar. Consulta los programas educativos y sus características en el sitio oficial de la Universidad Politécnica de Querétaro: https://www.upq.mx.",

    "equivalencias": "El reconocimiento o equivalencia de estudios depende de la revisión académica y de los requisitos institucionales. Solicita orientación a la UPQ mediante sus canales oficiales en https://www.upq.mx."
}

# Crear registros
registros = []

for intencion, lista_preguntas in preguntas.items():
    for pregunta in lista_preguntas:
        registros.append({
            "texto": pregunta,
            "intencion": intencion,
            "respuesta": respuestas[intencion]
        })

df_nuevo = pd.DataFrame(registros)

# Guardar el nuevo archivo sin modificar el anterior
ruta = Path("datos/dataset_upq_v2.csv")
df_nuevo.to_csv(ruta, index=False, encoding="utf-8-sig")

# Mostrar resultados
print("NUEVO DATASET CREADO")
print("--------------------")
print("Total de preguntas:", len(df_nuevo))
print("\nPreguntas por intención:")
print(df_nuevo["intencion"].value_counts())
print("\nValores faltantes:")
print(df_nuevo.isnull().sum())
print("\nArchivo guardado en:", ruta)
