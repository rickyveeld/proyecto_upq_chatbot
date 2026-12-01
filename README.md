# Chatbot UPQ - Asistente Virtual Universitario

## 1. Descripción del proyecto

Chatbot desarrollado mediante técnicas de Machine Learning y aprendizaje supervisado para identificar preguntas relacionadas con información y servicios de la Universidad Politécnica de Querétaro (UPQ).

El sistema utiliza procesamiento de lenguaje natural mediante TF-IDF y un modelo de clasificación Support Vector Machine (SVM) para identificar la intención de las consultas y proporcionar respuestas relacionadas con la información universitaria.

La aplicación cuenta con una interfaz interactiva desarrollada con Streamlit y un mecanismo de similitud textual que permite seleccionar respuestas más relacionadas con la pregunta del usuario.

## 2. Objetivo

Desarrollar un asistente virtual que facilite el acceso a información universitaria mediante preguntas escritas en lenguaje natural, utilizando algoritmos de aprendizaje supervisado para clasificar las consultas y proporcionar respuestas adecuadas.

## 3. Tecnologías utilizadas

- Python 3.11
- Pandas
- NumPy
- Scikit-learn
- TensorFlow / Keras
- Matplotlib
- Seaborn
- Joblib
- Streamlit
- Jupyter Notebook

## 4. Evolución y características del dataset

Durante el desarrollo se generaron cuatro versiones del conjunto de datos, realizando mejoras progresivas en la cantidad de preguntas y en la cobertura de información.

La versión final contiene:

- 970 registros.
- 21 intenciones.
- Entre 40 y 60 preguntas por intención.
- Tres columnas: `texto`, `intencion` y `respuesta`.
- Sin valores faltantes en los campos principales.

### Intenciones del chatbot

1. Admisiones
2. Becas
3. Biblioteca
4. Bolsa de trabajo
5. Calendario escolar
6. Carreras
7. Contacto
8. Control escolar
9. Costos y pagos
10. Despedida
11. Egresados
12. Equivalencias
13. Fuera de contexto
14. Movilidad
15. Posgrado
16. Preregistro
17. Préstamos
18. Recuperación de contraseña
19. Reinscripciones
20. Saludo
21. Servicios estudiantiles

## 5. Procesamiento de datos y vectorización

Se realizó una etapa de limpieza de texto que incluye:

- Conversión de texto a minúsculas.
- Eliminación de signos de puntuación.
- Normalización de espacios en blanco.

Posteriormente, se utilizó la técnica TF-IDF (Term Frequency-Inverse Document Frequency) para transformar las preguntas en representaciones numéricas que pudieran ser procesadas por los algoritmos de Machine Learning.

Para mejorar el desempeño del clasificador SVM se realizó una búsqueda de hiperparámetros mediante GridSearchCV y validación cruzada.

## 6. Modelos de aprendizaje supervisado

Se entrenaron y compararon tres modelos:

- Support Vector Machine (SVM).
- Regresión Logística.
- Red Neuronal.

Los modelos se evaluaron utilizando el mismo conjunto de prueba y métricas de clasificación: Accuracy, Precision, Recall y F1-score ponderado.

### Resultados de evaluación

| Modelo | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| SVM optimizado | 79.42% | 80.59% | 79.42% | 79.30% |
| Regresión Logística | 70.78% | 75.23% | 70.78% | 70.17% |
| Red Neuronal | 75.72% | 78.23% | 75.72% | 75.83% |

### Selección del modelo

Después de comparar los resultados, se seleccionó SVM optimizado como modelo principal, debido a que obtuvo el mejor F1-score ponderado, con aproximadamente 79.30%.

También se generaron matrices de confusión para analizar el comportamiento de los tres modelos e identificar las intenciones que presentan mayores dificultades de clasificación.

## 7. Funcionamiento del chatbot

El funcionamiento general del sistema es el siguiente:

1. El usuario introduce una pregunta en la interfaz.
2. El texto pasa por un proceso de limpieza.
3. La pregunta se transforma mediante el vectorizador TF-IDF.
4. El modelo SVM identifica la intención correspondiente.
5. El sistema compara la pregunta con los registros del dataset pertenecientes a la intención identificada.
6. Se selecciona la respuesta asociada a la pregunta con mayor similitud.
7. Si la similitud no alcanza el umbral establecido, se muestra un mensaje alternativo para evitar proporcionar una respuesta poco confiable.

## 8. Instalación y ejecución

### Requisitos

- Python 3.11
- Git
- Conexión a internet para descargar el repositorio y las dependencias.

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

### Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá en el navegador. Si no se abre automáticamente, ingresar a:

http://localhost:8501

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
│   └── dataset_upq_v4.csv
│
├── modelos/
│   ├── modelo.pkl
│   └── vectorizador.pkl
│
├── notebooks/
│   ├── entrenamiento_chatbot.ipynb
│   ├── matriz_svm_optimizado.png
│   ├── matriz_regresión_logística.png
│   └── matriz_red_neuronal.png
│
├── documentos/
│   └── fuentes.md
│
└── src/
```

## 10. Evaluación y resultados

La evaluación permitió comparar el desempeño de tres algoritmos de aprendizaje supervisado bajo las mismas condiciones de prueba.

El modelo SVM optimizado obtuvo el mejor resultado general, por lo que fue seleccionado para integrarse en la aplicación.

Las matrices de confusión permiten observar los aciertos y errores de clasificación para cada intención, mientras que las métricas de precisión, recall y F1-score proporcionan una evaluación más completa del rendimiento.

## 11. Conclusiones

El desarrollo del chatbot permitió aplicar diferentes técnicas de procesamiento de lenguaje natural y aprendizaje automático para construir un asistente virtual enfocado en información universitaria.

