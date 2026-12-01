import csv
import re
import unicodedata
from collections import Counter
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
ARCHIVO = BASE_DIR / "datos" / "dataset_upq_v4.csv"
MINIMO_POR_INTENCION = 40


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", str(texto).lower())
    texto = "".join(
        caracter
        for caracter in texto
        if not unicodedata.combining(caracter)
    )
    texto = re.sub(r"[^\w\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


PREGUNTAS_NUEVAS = {
    "becas": [
        "¿Qué apoyos económicos puede solicitar un estudiante de la UPQ?",
        "¿La universidad tiene algún programa de becas?",
        "Estoy buscando una beca para continuar mis estudios, ¿dónde reviso opciones?",
        "¿Qué pasos debo seguir para pedir una beca?",
        "¿Dónde puedo consultar las becas disponibles este periodo?",
        "¿Hay alguna beca para estudiantes con buen promedio?",
        "¿Qué documentos suelen solicitar para tramitar una beca?",
        "¿A qué área debo acudir para resolver dudas sobre una beca?",
        "¿Cómo me entero de las fechas para solicitar apoyo económico?",
        "¿Puedo renovar la beca si ya la recibí antes?",
        "¿Dónde publican los resultados de la convocatoria de becas?",
        "Necesito orientación sobre los apoyos económicos para alumnos.",
        "¿La UPQ ofrece becas para estudiantes de nuevo ingreso?",
        "¿Qué hago si tengo dudas sobre mi solicitud de beca?",
        "¿Cómo verifico el estado de mi trámite de beca?",
        "¿Cuándo puedo solicitar una beca escolar?",
        "¿Hay apoyos para estudiantes que tienen dificultades económicas?",
        "Quiero saber con quién puedo revisar los requisitos de una beca.",
        "¿Dónde encuentro información oficial sobre las convocatorias de becas?",
    ],
    "calendario_escolar": [
        "¿En qué fecha comienza el próximo cuatrimestre?",
        "¿Dónde reviso las fechas de inicio y fin de clases?",
        "¿La universidad ya publicó el calendario escolar vigente?",
        "¿Cuándo es el periodo de vacaciones para estudiantes?",
        "¿Qué días están marcados como suspensión de actividades?",
        "¿Cuándo se aplican los exámenes de este periodo?",
        "¿Dónde aparecen las fechas importantes del ciclo escolar?",
        "¿Cómo puedo saber cuándo regresamos después del receso?",
        "¿Cuándo terminan las actividades del cuatrimestre actual?",
        "¿En qué fecha inicia el próximo ciclo académico?",
        "¿El calendario indica los días festivos sin clases?",
        "¿Dónde consulto las fechas de evaluaciones y entregas?",
        "¿Cuándo será el receso escolar?",
        "¿Qué día comienzan las clases para el siguiente periodo?",
        "Necesito revisar el calendario académico actualizado, ¿dónde está?",
        "¿Hay clases durante el día festivo?",
        "¿Cuándo concluye el periodo escolar?",
        "¿En qué fechas están programadas las vacaciones?",
        "¿Cómo consulto si mañana hay suspensión de clases?",
        "¿Dónde publican los cambios al calendario escolar?",
    ],
    "costos_pagos": [
        "¿Dónde puedo consultar los costos escolares vigentes?",
        "¿Cuáles son las cuotas que se pagan durante el cuatrimestre?",
        "¿Qué opciones hay para pagar los servicios escolares?",
        "¿En qué portal puedo generar una referencia de pago?",
        "¿Cómo verifico si quedó registrado el pago de mi inscripción?",
        "¿Puedo pagar mis cuotas escolares por internet?",
        "¿Dónde descargo el recibo de un pago que ya hice?",
        "¿Qué debo hacer si mi pago no aparece reflejado?",
        "¿Cuándo vence el pago de reinscripción?",
        "¿Dónde reviso cuánto debo pagar para continuar estudiando?",
        "¿Cómo consulto el monto de la ficha para aspirantes?",
        "¿A quién contacto si tengo un problema con un pago escolar?",
        "¿Se puede pagar la inscripción en una sucursal bancaria?",
        "¿Qué referencia necesito para realizar mi pago de colegiatura?",
        "¿En qué sitio consulto los adeudos de la universidad?",
        "¿Dónde puedo conocer las cuotas del proceso de admisión?",
        "¿Cómo obtengo el comprobante después de pagar?",
        "¿Qué hago si me cobraron pero no recibí confirmación?",
        "¿Hay un calendario con las fechas límite de pago?",
        "¿La universidad publica los costos de cada trámite?",
    ],
    "despedida": [
        "Eso es todo por ahora, gracias.",
        "Gracias, con eso termino.",
        "Listo, ya me puedo ir.",
        "Ya quedó, me despido.",
        "Hasta la próxima, gracias.",
        "Por ahora no necesito nada más.",
        "Te agradezco el apoyo, hasta luego.",
        "Me voy, que tengas buen día.",
        "Con esto cierro la consulta, gracias.",
        "Bueno, eso era lo que quería saber. Adiós.",
        "Gracias por atenderme, hasta otra.",
        "Ya terminé mi consulta.",
        "Nos hablamos en otra ocasión.",
        "Eso era todo lo que necesitaba, gracias.",
        "Me retiro, que estés bien.",
        "Hasta la próxima consulta.",
        "Gracias, ya puedo continuar.",
        "No tengo más preguntas por ahora, hasta luego.",
        "Me despido, gracias por la orientación.",
        "Listo, muchas gracias y hasta pronto.",
    ],
    "egresados": [
        "¿Cómo puedo sumarme a la comunidad de egresados de la UPQ?",
        "¿Existe un portal para quienes ya terminaron una carrera?",
        "¿Dónde actualizo mi correo y teléfono como egresado?",
        "¿Qué actividades organiza la universidad para sus exalumnos?",
        "¿Cómo puedo ponerme en contacto con el área de seguimiento de egresados?",
        "¿La UPQ ofrece servicios para quienes ya se graduaron?",
        "¿Dónde puedo registrar mi trayectoria laboral después de egresar?",
        "¿Cómo recupero el acceso al portal de egresados?",
        "¿Puedo participar en eventos aunque ya no sea estudiante?",
        "¿Cómo recibo noticias de la comunidad de egresados?",
        "¿Puedo actualizar mis datos profesionales en el registro de egresados?",
        "¿Con quién reviso una duda relacionada con mi registro como egresado?",
        "¿La universidad tiene algún programa de vinculación con egresados?",
        "¿Cómo confirmo que mi perfil quedó registrado como exalumno?",
        "¿Dónde se anuncian las reuniones de egresados?",
        "¿Qué debo hacer para crear mi perfil de egresado?",
        "Terminé mis estudios, ¿cómo me integro al programa de seguimiento?",
        "¿Cómo puedo apoyar a la universidad como egresado?",
        "¿Dónde consulto los servicios disponibles para graduados?",
        "¿Cómo mantengo actualizada mi información en el portal de egresados?",
    ],
    "recuperacion_contrasena": [
        "Ya no recuerdo la contraseña de mi cuenta institucional, ¿cómo la restablezco?",
        "¿Qué hago si el portal no acepta mi contraseña?",
        "Necesito cambiar la clave de acceso de mi cuenta de alumno.",
        "¿Dónde puedo recuperar las credenciales para entrar al sistema escolar?",
        "Mi contraseña expiró y no puedo iniciar sesión, ¿qué hago?",
        "¿Cómo desbloqueo mi cuenta del portal universitario?",
        "¿A qué página debo ir para restablecer mi clave?",
        "Perdí el acceso al correo institucional, ¿cómo recupero mi cuenta?",
        "¿Cómo puedo solicitar una nueva contraseña del sistema integral?",
        "¿Qué pasos sigo si olvidé mi clave institucional?",
        "El sistema dice que mis credenciales son incorrectas, ¿cómo lo soluciono?",
        "¿Dónde pido ayuda para recuperar el acceso a mi cuenta?",
        "¿Puedo restablecer la contraseña sin ir a servicios escolares?",
        "Mi cuenta de estudiante quedó bloqueada; ¿cómo vuelvo a entrar?",
        "¿Cómo actualizo la contraseña del portal de alumnos?",
        "No me llega el enlace para cambiar mi clave, ¿qué hago?",
        "¿Con quién reviso un problema para iniciar sesión en la plataforma?",
        "¿Cómo recupero mi usuario y contraseña de estudiante?",
        "¿Hay algún procedimiento para recuperar mi acceso al sistema escolar?",
        "Necesito volver a entrar a la plataforma y no recuerdo mi clave.",
    ],
    "reinscripciones": [
        "¿Cuándo empieza el trámite de reinscripción para el próximo cuatrimestre?",
        "¿En qué sistema puedo completar mi reinscripción?",
        "¿Qué fechas debo tener presentes para reinscribirme?",
        "¿Cómo confirmo que mi reinscripción quedó registrada?",
        "¿Dónde puedo revisar las materias disponibles para el siguiente periodo?",
        "¿Qué hago si el sistema no me deja reinscribirme?",
        "¿Puedo modificar mi carga académica después de inscribirme?",
        "¿A quién solicito ayuda con mi proceso de reinscripción?",
        "¿Dónde consulto si tengo algún requisito pendiente para reinscribirme?",
        "¿Cómo sé si ya puedo elegir mis materias del próximo cuatrimestre?",
        "¿Qué pasa si no hice la reinscripción en la fecha indicada?",
        "¿Hay una guía para realizar la reinscripción paso a paso?",
        "¿Cuándo se habilita el portal para seleccionar asignaturas?",
        "¿Cómo verifico mi horario después de reinscribirme?",
        "¿Es posible corregir una materia seleccionada durante la reinscripción?",
        "¿Dónde publican el periodo de registro de materias?",
        "Necesito apoyo porque no puedo completar la reinscripción en línea.",
    ],
    "saludo": [
        "Hola, ¿me puedes ayudar?",
        "Buen día, tengo una consulta.",
        "Buenas tardes, ¿estás disponible?",
        "Hola, necesito información de la UPQ.",
        "Qué tal, quisiera hacerte una pregunta.",
        "Hola, ¿cómo funciona este asistente?",
        "Saludos, ¿me apoyas con una duda?",
        "Hola, ¿puedo consultarte algo?",
        "Hey, ¿me ayudas un momento?",
        "Buenas noches, quisiera hacer una consulta.",
        "Hola, ¿me das información?",
        "Hola, asistente, tengo una pregunta.",
        "¿Qué tal? Necesito orientación.",
        "Hola, ¿puedes responder una duda?",
        "Buen día, ¿me ayudas con información?",
        "¡Hola! Quiero consultar algo.",
        "Buenas, ¿puedo hacerte una pregunta?",
        "Hola, ¿sigues ahí?",
        "Un saludo, quisiera pedir ayuda.",
        "Qué onda, ¿me puedes orientar?",
    ],
    "titulacion": [
        "¿Qué modalidades de titulación están disponibles para mi carrera?",
        "¿Cuál es el primer paso para comenzar mi titulación?",
        "¿Dónde consulto los requisitos para obtener el título?",
        "Ya concluí mis materias, ¿cómo inicio el trámite de titulación?",
        "¿Qué documentos debo reunir para solicitar mi título?",
        "¿Cómo doy seguimiento a mi proceso de titulación?",
        "¿A qué oficina llevo la documentación para titularme?",
        "¿Cuánto tiempo tarda normalmente la entrega del título?",
        "¿Cómo puedo saber si mi título ya está listo?",
        "¿Dónde solicito información sobre la cédula profesional?",
        "¿Hay diferentes opciones para titularse en la UPQ?",
        "¿Qué requisitos debo cumplir antes de iniciar la titulación?",
        "¿Quién puede orientarme sobre los trámites para graduarme?",
        "¿Cómo reviso el avance de mi solicitud de título?",
        "¿Dónde entrego el expediente de titulación?",
        "¿Qué pasos siguen después de terminar la carrera para obtener el título?",
        "¿Debo hacer una cita para iniciar mi trámite de titulación?",
        "¿Cómo solicito una constancia de que estoy en proceso de titulación?",
        "¿Dónde consulto las fechas de recepción de documentos para titularme?",
        "¿Puedo revisar en línea el estado de mi trámite de título?",
    ],
}


def main():
    if not ARCHIVO.exists():
        raise FileNotFoundError(f"No se encontró el dataset: {ARCHIVO}")

    with ARCHIVO.open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if lector.fieldnames != ["texto", "intencion"]:
            raise ValueError(
                "El dataset v4 debe tener exactamente las columnas "
                "'texto' e 'intencion'."
            )
        filas = list(lector)

    if not filas:
        raise ValueError("El dataset no contiene preguntas.")

    conteos = Counter()
    normalizados_existentes = {}
    for numero, fila in enumerate(filas, start=2):
        texto = (fila.get("texto") or "").strip()
        intencion = (fila.get("intencion") or "").strip()
        if not texto or not intencion:
            raise ValueError(f"Hay un texto o intención vacío en la fila {numero}.")

        clave = normalizar(texto)
        if clave in normalizados_existentes:
            raise ValueError(
                "El dataset ya contiene preguntas duplicadas: "
                f"'{normalizados_existentes[clave]}' y '{texto}'."
            )
        normalizados_existentes[clave] = texto
        conteos[intencion] += 1

    nuevas_filas = []
    for intencion, preguntas in PREGUNTAS_NUEVAS.items():
        faltantes = max(0, MINIMO_POR_INTENCION - conteos[intencion])
        agregadas = 0
        for texto in preguntas:
            clave = normalizar(texto)
            if clave in normalizados_existentes:
                continue
            if agregadas >= faltantes:
                break

            nuevas_filas.append({"texto": texto, "intencion": intencion})
            normalizados_existentes[clave] = texto
            agregadas += 1

        if agregadas < faltantes:
            raise ValueError(
                f"Faltan {faltantes - agregadas} preguntas únicas para "
                f"'{intencion}'. No se escribió ningún cambio."
            )

    if nuevas_filas:
        with ARCHIVO.open("a", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(
                archivo,
                fieldnames=["texto", "intencion"],
                lineterminator="\n",
            )
            escritor.writerows(nuevas_filas)

    resultado = Counter(conteos)
    resultado.update(fila["intencion"] for fila in nuevas_filas)
    print("Dataset actualizado:", ARCHIVO)
    print("Preguntas agregadas:", len(nuevas_filas))
    print("Total de preguntas:", sum(resultado.values()))
    print("Intenciones:", len(resultado))
    print("\nPreguntas por intención:")
    for intencion in sorted(resultado):
        print(f"{intencion}: {resultado[intencion]}")


if __name__ == "__main__":
    main()
