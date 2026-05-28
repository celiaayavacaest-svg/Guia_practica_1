import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================
# CONFIGURACIÓN
# =========================================================

st.set_page_config(
    page_title="Metodologías de Minería de Datos",
    page_icon="📊",
    layout="wide"
)

# =========================================================
# ENCABEZADO INSTITUCIONAL
# =========================================================

# SI EL LOGO GENERA ERROR COMENTA ESTA LÍNEA
st.image("logo.png", width=400)

st.markdown("""
<div style='text-align: center;'>

<h1 style='color:#0B5394;'>
Metodologías para el Proceso de Minería de Datos
</h1>

<h3>
Proyecto Comparativo
</h3>

<hr style='border:1px solid #D3D3D3;'>

<h4>
Instituto Superior Tecnológico del Azuay
</h4>

<h4>
Periodo Académico 31-2026-1P
</h4>

<h4>
Carrera de Tecnología Superior en Big Data
</h4>

</div>
""", unsafe_allow_html=True)

# =========================================================
# INFORMACIÓN ACADÉMICA
# =========================================================

col1, col2 = st.columns(2)

with col1:

    st.info("""
    ### Docente
    
    Ing. Verónica Chimbo
    """)

with col2:

    st.info("""
    ### Asignatura
    
    Minería de Datos I
    """)

# =========================================================
# DATOS DEL ESTUDIANTE
# =========================================================

st.markdown("## 👨‍🎓 Datos del estudiante")

st.write("""
**Nombre:** Celia  
**Apellido:** Ayavaca  
**Correo electrónico:** celia.ayavaca.est@tecazuay.edu.ec
""")

st.divider()

# =========================================================
# INTRODUCCIÓN
# =========================================================

st.markdown("""
## Introducción

La minería de datos permite descubrir patrones,
relaciones y conocimiento útil a partir de grandes
cantidades de información.

En este proyecto se analizan las metodologías
KDD, CRISP-DM, SEMMA y TDSP, identificando
sus fases, ventajas, desventajas y aplicaciones
en escenarios reales.

Además, se desarrolla una aplicación práctica
utilizando datasets académicos reales de estudiantes,
realizando procesos de exploración, visualización,
transformación y análisis de datos mediante Streamlit.
""")

st.divider()

# =========================================================
# MENÚ LATERAL
# =========================================================

st.sidebar.title("📚 Menú")

opcion = st.sidebar.radio(
    "Seleccione una metodología",
    [
        "Inicio",
        "KDD",
        "CRISP-DM",
        "SEMMA",
        "TDSP",
        "Comparativa"
    ]
)

# =========================================================
# FUNCIÓN APLICACIÓN PRÁCTICA
# =========================================================

def aplicacion_practica(metodologia):

    st.subheader("📊 Aplicación Práctica")

    st.write(f"""
    En esta sección se aplica la metodología
    {metodologia} utilizando datasets reales
    de estudiantes.
    """)

    # =====================================================
    # DATASET
    # =====================================================

    archivo = st.selectbox(
        "Seleccione un dataset",
        [
            "EC.5. ESTUDIANTES-0105975569-20260421083556.xls",
            "EC.5. ESTUDIANTES-0105975569-20260421084149.xls"
        ]
    )

    try:

        df = pd.read_excel(archivo)

        # =================================================
        # KDD
        # =================================================

        if metodologia == "KDD":

            st.markdown("""
            ## 🔹 Fase 1: Selección de datos

            En esta fase se selecciona el conjunto
            de datos que será utilizado para el
            análisis académico.
            """)

            st.subheader("📌 Vista previa del dataset")
            st.dataframe(df.head())

            st.markdown("""
            ## 🔹 Fase 2: Preprocesamiento

            Se revisa la calidad de los datos,
            dimensiones y posibles inconsistencias.
            """)

            st.subheader("📌 Dimensiones del conjunto de datos")

            filas, columnas = df.shape

            st.write(f"Filas: {filas}")
            st.write(f"Columnas: {columnas}")

            st.subheader("📌 Información de columnas")

            info = pd.DataFrame({
                "Columna": df.columns,
                "Tipo de dato": df.dtypes.values
            })

            st.dataframe(info)

            st.markdown("""
            ## 🔹 Fase 3: Transformación

            En esta etapa los datos son preparados
            para facilitar su análisis.
            """)

            st.subheader("📌 Valores nulos")

            st.write(df.isnull().sum())

            st.subheader("📌 Transformación de datos")

            st.write("""
            Durante esta etapa se pueden eliminar
            valores nulos, convertir variables y
            preparar la información para futuros
            modelos de Machine Learning.
            """)

            st.markdown("""
            ## 🔹 Fase 4: Minería de datos

            Se aplican técnicas de análisis y
            visualización para descubrir patrones.
            """)

            st.subheader("📌 Estadísticas descriptivas")

            st.write(df.describe())

            columnas_numericas = df.select_dtypes(
                include="number"
            ).columns

            if len(columnas_numericas) > 0:

                st.subheader("📌 Visualización de datos")

                columna = st.selectbox(
                    "Seleccione una columna numérica",
                    columnas_numericas
                )

                fig, ax = plt.subplots()

                df[columna].hist(ax=ax)

                ax.set_title(f"Histograma de {columna}")

                ax.set_xlabel(columna)

                ax.set_ylabel("Frecuencia")

                st.pyplot(fig)

            st.markdown("""
            ## 🔹 Fase 5: Evaluación

            Se verifican los resultados obtenidos
            durante el análisis de información.
            """)

            st.markdown("""
            ## 🔹 Fase 6: Presentación del conocimiento

            Finalmente se interpretan y presentan
            los resultados encontrados.
            """)

            st.subheader("📌 Interpretación de resultados")

            st.write("""
            El análisis permitió identificar patrones
            importantes dentro del dataset académico,
            facilitando la comprensión de la estructura
            de los datos y apoyando futuras decisiones.
            """)

        # =================================================
        # CRISP-DM
        # =================================================

        elif metodologia == "CRISP-DM":

            st.markdown("""
            ## 🔹 Fase 1: Comprensión del negocio

            Se define el objetivo del análisis
            y la importancia del estudio de datos
            académicos.
            """)

            st.markdown("""
            ## 🔹 Fase 2: Comprensión de los datos

            Se explora el dataset para conocer
            la estructura de la información.
            """)

            st.subheader("📌 Vista previa del dataset")
            st.dataframe(df.head())

            st.subheader("📌 Dimensiones del conjunto de datos")

            filas, columnas = df.shape

            st.write(f"Filas: {filas}")
            st.write(f"Columnas: {columnas}")

            st.subheader("📌 Información de columnas")

            info = pd.DataFrame({
                "Columna": df.columns,
                "Tipo de dato": df.dtypes.values
            })

            st.dataframe(info)

            st.markdown("""
            ## 🔹 Fase 3: Preparación de los datos

            Se revisan datos faltantes y se prepara
            la información para el análisis.
            """)

            st.subheader("📌 Valores nulos")

            st.write(df.isnull().sum())

            st.subheader("📌 Transformación de datos")

            st.write("""
            En esta etapa se organizan los datos,
            eliminando inconsistencias y preparando
            variables útiles para futuros modelos.
            """)

            st.markdown("""
            ## 🔹 Fase 4: Modelado

            Se realizan análisis gráficos y
            exploratorios sobre los datos.
            """)

            st.subheader("📌 Estadísticas descriptivas")

            st.write(df.describe())

            columnas_numericas = df.select_dtypes(
                include="number"
            ).columns

            if len(columnas_numericas) > 0:

                st.subheader("📌 Visualización de datos")

                columna = st.selectbox(
                    "Seleccione una columna numérica",
                    columnas_numericas
                )

                fig, ax = plt.subplots()

                df[columna].hist(ax=ax)

                ax.set_title(f"Histograma de {columna}")

                ax.set_xlabel(columna)

                ax.set_ylabel("Frecuencia")

                st.pyplot(fig)

            st.markdown("""
            ## 🔹 Fase 5: Evaluación

            Se interpretan los resultados obtenidos
            durante el análisis exploratorio.
            """)

            st.markdown("""
            ## 🔹 Fase 6: Despliegue

            Los resultados son presentados mediante
            una aplicación interactiva desarrollada
            en Streamlit.
            """)

            st.subheader("📌 Interpretación de resultados")

            st.write("""
            El análisis exploratorio permitió
            comprender mejor el comportamiento
            de los datos y detectar información
            importante dentro del dataset.
            """)

        # =================================================
        # SEMMA
        # =================================================

        elif metodologia == "SEMMA":

            st.markdown("""
            ## 🔹 Fase 1: Muestrear

            Se selecciona el conjunto de datos
            académico que será utilizado.
            """)

            st.subheader("📌 Vista previa del dataset")
            st.dataframe(df.head())

            st.markdown("""
            ## 🔹 Fase 2: Explorar

            Se exploran dimensiones, columnas
            y características principales.
            """)

            st.subheader("📌 Dimensiones del conjunto de datos")

            filas, columnas = df.shape

            st.write(f"Filas: {filas}")
            st.write(f"Columnas: {columnas}")

            st.subheader("📌 Información de columnas")

            info = pd.DataFrame({
                "Columna": df.columns,
                "Tipo de dato": df.dtypes.values
            })

            st.dataframe(info)

            st.subheader("📌 Estadísticas descriptivas")

            st.write(df.describe())

            st.markdown("""
            ## 🔹 Fase 3: Modificar

            Los datos se limpian y transforman
            para mejorar su calidad.
            """)

            st.subheader("📌 Valores nulos")

            st.write(df.isnull().sum())

            st.subheader("📌 Transformación de datos")

            st.write("""
            Se pueden eliminar datos faltantes,
            transformar variables y organizar
            información relevante.
            """)

            st.markdown("""
            ## 🔹 Fase 4: Modelar

            Se aplican técnicas gráficas para
            representar el comportamiento
            de los datos.
            """)

            columnas_numericas = df.select_dtypes(
                include="number"
            ).columns

            if len(columnas_numericas) > 0:

                st.subheader("📌 Visualización de datos")

                columna = st.selectbox(
                    "Seleccione una columna numérica",
                    columnas_numericas
                )

                fig, ax = plt.subplots()

                df[columna].hist(ax=ax)

                ax.set_title(f"Histograma de {columna}")

                ax.set_xlabel(columna)

                ax.set_ylabel("Frecuencia")

                st.pyplot(fig)

            st.markdown("""
            ## 🔹 Fase 5: Evaluar

            Finalmente se interpretan los
            resultados obtenidos.
            """)

            st.subheader("📌 Interpretación de resultados")

            st.write("""
            El análisis permitió identificar
            tendencias importantes dentro del
            dataset y comprender mejor la
            distribución de los datos.
            """)

        # =================================================
        # TDSP
        # =================================================

        elif metodologia == "TDSP":

            st.markdown("""
            ## 🔹 Fase 1: Comprensión del negocio

            Se define el objetivo principal
            del análisis de datos académicos.
            """)

            st.markdown("""
            ## 🔹 Fase 2: Adquisición y comprensión de datos

            Se cargan y exploran los datasets
            seleccionados.
            """)

            st.subheader("📌 Vista previa del dataset")
            st.dataframe(df.head())

            st.subheader("📌 Dimensiones del conjunto de datos")

            filas, columnas = df.shape

            st.write(f"Filas: {filas}")
            st.write(f"Columnas: {columnas}")

            st.subheader("📌 Información de columnas")

            info = pd.DataFrame({
                "Columna": df.columns,
                "Tipo de dato": df.dtypes.values
            })

            st.dataframe(info)

            st.subheader("📌 Valores nulos")

            st.write(df.isnull().sum())

            st.markdown("""
            ## 🔹 Fase 3: Modelado

            Se preparan los datos y se realizan
            análisis estadísticos y gráficos.
            """)

            st.subheader("📌 Estadísticas descriptivas")

            st.write(df.describe())

            columnas_numericas = df.select_dtypes(
                include="number"
            ).columns

            if len(columnas_numericas) > 0:

                st.subheader("📌 Visualización de datos")

                columna = st.selectbox(
                    "Seleccione una columna numérica",
                    columnas_numericas
                )

                fig, ax = plt.subplots()

                df[columna].hist(ax=ax)

                ax.set_title(f"Histograma de {columna}")

                ax.set_xlabel(columna)

                ax.set_ylabel("Frecuencia")

                st.pyplot(fig)

            st.subheader("📌 Transformación de datos")

            st.write("""
            Los datos pueden transformarse y
            prepararse para futuros procesos
            predictivos y de Machine Learning.
            """)

            st.markdown("""
            ## 🔹 Fase 4: Despliegue

            Los resultados son mostrados
            mediante una aplicación web.
            """)

            st.markdown("""
            ## 🔹 Fase 5: Aceptación del cliente

            Se validan los resultados y el
            correcto funcionamiento del sistema.
            """)

            st.subheader("📌 Interpretación de resultados")

            st.write("""
            El análisis permitió comprender
            mejor el comportamiento de los datos
            académicos y visualizar información
            relevante para la toma de decisiones.
            """)

    except:

        st.error(
            "No se pudo cargar el archivo Excel."
        )

# =========================================================
# INICIO
# =========================================================

if opcion == "Inicio":

    st.header("🏠 Bienvenido")

    st.markdown("""
    ## Objetivo General

    Analizar y comparar metodologías utilizadas
    en proyectos de minería de datos y ciencia
    de datos.

    ## Actividades desarrolladas

    ✅ Investigación de metodologías  
    ✅ Identificación de fases  
    ✅ Comparación entre metodologías  
    ✅ Exploración de datasets  
    ✅ Visualización de información  
    ✅ Desarrollo de aplicación interactiva  
    """)

# =========================================================
# KDD
# =========================================================

elif opcion == "KDD":

    st.header("📘 Metodología KDD")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Descripción",
        "Fases",
        "Ventajas",
        "Desventajas",
        "Empresas",
        "Aplicación"
    ])

    with tab1:

        st.write("""
        KDD (Knowledge Discovery in Databases)
        es una metodología orientada al
        descubrimiento de conocimiento útil
        a partir de bases de datos.

        Su objetivo principal es transformar
        datos en información valiosa mediante
        procesos de análisis y minería de datos.
        """)

    with tab2:

        fases = pd.DataFrame({

            "Fase": [
                "Selección de datos",
                "Preprocesamiento",
                "Transformación",
                "Minería de datos",
                "Evaluación",
                "Presentación del conocimiento"
            ],

            "Descripción": [
                "Selección de información relevante.",
                "Limpieza y organización.",
                "Transformación de variables.",
                "Aplicación de técnicas analíticas.",
                "Validación de resultados.",
                "Presentación del conocimiento generado."
            ]
        })

        st.dataframe(fases, use_container_width=True)

    with tab3:

        st.write("""
        ✔ Descubre patrones ocultos.  
        ✔ Facilita toma de decisiones.  
        ✔ Analiza grandes volúmenes de datos.  
        ✔ Genera conocimiento útil.
        """)

    with tab4:

        st.write("""
        ✘ Puede ser complejo.  
        ✘ Requiere datos de calidad.  
        ✘ Consume tiempo en grandes proyectos.  
        ✘ Necesita experiencia técnica.
        """)

    with tab5:

        empresas = pd.DataFrame({

            "Empresa": [
                "Google",
                "Amazon",
                "IBM"
            ],

            "Uso": [
                "Análisis de usuarios",
                "Recomendación de productos",
                "Analítica empresarial"
            ]
        })

        st.table(empresas)

    with tab6:

        aplicacion_practica("KDD")

# =========================================================
# CRISP-DM
# =========================================================

elif opcion == "CRISP-DM":

    st.header("📗 Metodología CRISP-DM")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Descripción",
        "Fases",
        "Ventajas",
        "Desventajas",
        "Empresas",
        "Aplicación"
    ])

    with tab1:

        st.write("""
        CRISP-DM es una metodología estándar
        utilizada en proyectos de minería de datos.

        Permite organizar el proceso desde
        la comprensión del problema hasta
        el despliegue de soluciones.
        """)

    with tab2:

        fases = pd.DataFrame({

            "Fase": [
                "Comprensión del negocio",
                "Comprensión de los datos",
                "Preparación de los datos",
                "Modelado",
                "Evaluación",
                "Despliegue"
            ],

            "Descripción": [
                "Definir objetivos.",
                "Explorar información.",
                "Preparar datos.",
                "Construir modelos.",
                "Evaluar resultados.",
                "Implementar solución."
            ]
        })

        st.dataframe(fases, use_container_width=True)

    with tab3:

        st.write("""
        ✔ Flexible y adaptable.  
        ✔ Muy utilizada en empresas.  
        ✔ Facilita organización del proyecto.  
        ✔ Compatible con distintas herramientas.
        """)

    with tab4:

        st.write("""
        ✘ Puede requerir bastante tiempo.  
        ✘ Necesita documentación constante.  
        ✘ Algunas fases son complejas.  
        ✘ Requiere planificación adecuada.
        """)

    with tab5:

        empresas = pd.DataFrame({

            "Empresa": [
                "IBM",
                "Oracle",
                "Microsoft"
            ],

            "Uso": [
                "Analítica empresarial",
                "Minería de datos",
                "Inteligencia artificial"
            ]
        })

        st.table(empresas)

    with tab6:

        aplicacion_practica("CRISP-DM")

# =========================================================
# SEMMA
# =========================================================

elif opcion == "SEMMA":

    st.header("📙 Metodología SEMMA")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Descripción",
        "Fases",
        "Ventajas",
        "Desventajas",
        "Empresas",
        "Aplicación"
    ])

    with tab1:

        st.write("""
        SEMMA es una metodología desarrollada
        por SAS Institute enfocada en minería
        de datos y análisis estadístico.

        Se centra principalmente en el análisis,
        modelado y evaluación de información.
        """)

    with tab2:

        fases = pd.DataFrame({

            "Fase": [
                "Muestrear",
                "Explorar",
                "Modificar",
                "Modelar",
                "Evaluar"
            ],

            "Descripción": [
                "Seleccionar muestras.",
                "Explorar información.",
                "Transformar datos.",
                "Aplicar modelos.",
                "Evaluar resultados."
            ]
        })

        st.dataframe(fases, use_container_width=True)

    with tab3:

        st.write("""
        ✔ Buen enfoque estadístico.  
        ✔ Facilita modelado de datos.  
        ✔ Optimiza análisis avanzados.  
        ✔ Útil para minería de datos.
        """)

    with tab4:

        st.write("""
        ✘ Dependencia de SAS.  
        ✘ Puede ser costosa.  
        ✘ Menor flexibilidad.  
        ✘ Requiere conocimientos técnicos.
        """)

    with tab5:

        empresas = pd.DataFrame({

            "Empresa": [
                "SAS",
                "HP",
                "Bank of America"
            ],

            "Uso": [
                "Analítica avanzada",
                "Procesamiento empresarial",
                "Predicción financiera"
            ]
        })

        st.table(empresas)

    with tab6:

        aplicacion_practica("SEMMA")

# =========================================================
# TDSP
# =========================================================

elif opcion == "TDSP":

    st.header("📕 Metodología TDSP")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Descripción",
        "Fases",
        "Ventajas",
        "Desventajas",
        "Empresas",
        "Aplicación"
    ])

    with tab1:

        st.write("""
        TDSP (Team Data Science Process)
        es una metodología creada por Microsoft
        para proyectos modernos de ciencia de datos.

        Está orientada al trabajo colaborativo,
        automatización y despliegue de soluciones.
        """)

    with tab2:

        fases = pd.DataFrame({

            "Fase": [
                "Comprensión del negocio",
                "Adquisición y comprensión de datos",
                "Modelado",
                "Despliegue",
                "Aceptación del cliente"
            ],

            "Descripción": [
                "Definir objetivos.",
                "Recolectar y analizar datos.",
                "Construir modelos.",
                "Implementar solución.",
                "Validar resultados."
            ]
        })

        st.dataframe(fases, use_container_width=True)

    with tab3:

        st.write("""
        ✔ Favorece trabajo colaborativo.  
        ✔ Compatible con IA.  
        ✔ Flexible y moderna.  
        ✔ Facilita despliegue de modelos.
        """)

    with tab4:

        st.write("""
        ✘ Requiere experiencia técnica.  
        ✘ Mayor complejidad.  
        ✘ Necesita buena organización.  
        ✘ Puede requerir infraestructura avanzada.
        """)

    with tab5:

        empresas = pd.DataFrame({

            "Empresa": [
                "Microsoft",
                "Azure",
                "LinkedIn"
            ],

            "Uso": [
                "Ciencia de datos",
                "Cloud computing",
                "Análisis predictivo"
            ]
        })

        st.table(empresas)

    with tab6:

        aplicacion_practica("TDSP")

# =========================================================
# COMPARATIVA
# =========================================================

elif opcion == "Comparativa":

    st.header("📊 Comparativa General")

    comparativa = pd.DataFrame({

        "Aspecto": [
            "Cantidad de fases",
            "Orientación",
            "Uso empresarial",
            "Nivel técnico",
            "Flexibilidad",
            "Enfoque principal",
            "Complejidad",
            "Aplicación común"
        ],

        "KDD": [
            "6",
            "Descubrimiento de conocimiento",
            "Alto",
            "Medio",
            "Media",
            "Análisis de datos",
            "Media",
            "Minería de datos"
        ],

        "CRISP-DM": [
            "6",
            "Minería de datos",
            "Muy alto",
            "Medio",
            "Alta",
            "Gestión de proyectos",
            "Media",
            "Análisis empresarial"
        ],

        "SEMMA": [
            "5",
            "Modelado estadístico",
            "Alto",
            "Alto",
            "Media",
            "Análisis estadístico",
            "Alta",
            "Predicción y modelado"
        ],

        "TDSP": [
            "5",
            "Ciencia de datos",
            "Muy alto",
            "Alto",
            "Alta",
            "IA y colaboración",
            "Alta",
            "Proyectos modernos de IA"
        ]
    })

    st.dataframe(comparativa, use_container_width=True)

    st.subheader("📌 Conclusión")

    st.write("""
    Las metodologías analizadas presentan
    características diferentes dependiendo
    del tipo de proyecto y necesidades
    organizacionales.

    KDD se enfoca en descubrir conocimiento,
    CRISP-DM destaca por su estructura y
    flexibilidad, SEMMA posee un fuerte
    enfoque estadístico y TDSP está orientada
    a proyectos modernos de ciencia de datos
    e inteligencia artificial.

    La aplicación práctica permitió comprender
    cómo estas metodologías pueden aplicarse
    utilizando datasets académicos reales.
    """)

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "Proyecto académico desarrollado con Streamlit."
)