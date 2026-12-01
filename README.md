# Chatbot UPQ - Asistente Virtual Universitario

## 1. Descripción del proyecto

Chatbot desarrollado mediante técnicas de Machine Learning y aprendizaje supervisado para identificar preguntas relacionadas con información y servicios de la Universidad Politécnica de Querétaro (UPQ).

El sistema utiliza procesamiento de lenguaje natural mediante TF-IDF y un modelo de clasificación Support Vector Machine (SVM), con el propósito de identificar la intención de las preguntas y proporcionar respuestas relacionadas con los servicios universitarios.

## 2. Objetivo

Desarrollar un asistente virtual que facilite el acceso a información universitaria mediante preguntas escritas en lenguaje natural.

## 3. Tecnologías utilizadas

- Python 3.11
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Streamlit

## 4. Categorías de información

El modelo actual reconoce 12 categorías:

1. Admisiones
2. Biblioteca
3. Bolsa de trabajo
4. Carreras
5. Contacto
6. Control escolar
7. Equivalencias
8. Movilidad
9. Posgrado
10. Preregistro
11. Préstamos
12. Servicios estudiantiles

## 5. Requisitos

- Python 3.11
- Git
- Conexión a internet para descargar el repositorio y las dependencias.

## 6. Instalación

### Clonar el repositorio

```bash
git clone https://github.com/rickyveeld/proyecto_upq_chatbot.git
```

### Acceder a la carpeta

```bash
cd proyecto_upq_chatbot
```

### Crear un entorno virtual

```bash
python -m venv venv
```

### Activar el entorno en Windows

```bash
venv\Scripts\activate
```

### Instalar las dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 7. Ejecución del chatbot

Para iniciar la aplicación, ejecutar:

```bash
streamlit run app.py
```

Streamlit abrirá la aplicación en el navegador.

Si no se abre automáticamente, ingresar a:

http://localhost:8501

## 8. Modelo de Machine Learning

Se entrenaron y compararon dos algoritmos de aprendizaje supervisado:

- Support Vector Machine (SVM).
- Regresión Logística.

El modelo SVM fue seleccionado por obtener mejores resultados en la evaluación.

### Resultados de evaluación

| Modelo | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| SVM | 0.8067 | 0.8295 | 0.8067 | 0.8009 |
| Regresión Logística | 0.6975 | 0.7205 | 0.6975 | 0.6914 |

## 9. Estructura del proyecto

```text
proyecto_upq_chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── datos/
│   ├── dataset_upq.csv
│   ├── dataset_upq_v2.csv
│   └── dataset_upq_v3.csv
│
├── modelos/
│   ├── modelo.pkl
│   └── vectorizador.pkl
│
├── notebooks/
│   └── entrenamiento_chatbot.ipynb
│
├── documentos/
│   └── fuentes.md
│
└── src/
```

## 10. Limitaciones de la versión actual

Esta versión utiliza clasificación de intenciones mediante SVM y respuestas asociadas a las categorías identificadas.

El sistema todavía no incorpora búsqueda semántica avanzada ni recuperación automática de información desde internet. Por ello, algunas respuestas pueden ser generales o no corresponder completamente a la pregunta del usuario.

## 11. Mejoras futuras

- Ampliación de la base de conocimiento.
- Incorporación de información institucional oficial.
- Implementación de búsqueda semántica.
- Mejora de la precisión en la identificación de intenciones.
- Respuestas más específicas y contextualizadas.
