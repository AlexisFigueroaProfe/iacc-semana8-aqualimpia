# 💧 Proyecto Analítico: Tratamiento de Aguas Residuales - AquaLimpia S.A.

## 📑 Relevancia de la Documentación Técnica
La documentación técnica es el puente crítico entre el equipo de ciencia de datos y las áreas de negocio (Operaciones y Gestión Ambiental). Su contribución principal radica en asegurar la reproducibilidad del proyecto, permitir que cualquier analista pueda auditar el flujo de trabajo sin leer el código fuente, y entregar contexto claro a la gerencia para la toma de decisiones operativas y regulatorias.

## 🎯 Objetivos
* Analizar el comportamiento histórico de las plantas de tratamiento de aguas residuales de AquaLimpia S.A.
* Identificar los patrones de incumplimiento intermitentes en los niveles de demanda biológica de oxígeno (DBO) y en la eficiencia general del tratamiento.
* Automatizar la generación de reportes segmentados que sustenten evidencia analítica ante organismos fiscalizadores y faciliten acciones correctivas internas.

## ⚙️ Proceso (Flujo de Trabajo Reproducible)
1. **Configuración del Entorno:** Aislamiento del proyecto mediante un entorno virtual (`venv`) y gestión de dependencias (Pandas, NumPy, Matplotlib, SciPy, Joblib) para asegurar la compatibilidad en cualquier sistema.
2. **Ingesta y Calidad de Datos:** Lectura estructurada del dataset (`dataset_set_A_aguas_residuales.xlsx`) y validación de integridad para evitar riesgos en la toma de decisiones operativas.
3. **Procesamiento Modular:** Aplicación de buenas prácticas de programación separando la lógica de transformación (`procesamiento.py`) del orquestador (`main.py`), permitiendo escalar el código si se añaden más plantas en el futuro.
4. **Análisis Exploratorio:** Desarrollo de un dashboard interactivo documentado en un Notebook para visualizar el estado de cumplimiento normativo y la distribución del DBO de salida por planta.

## 📊 Resultados Generados
* **Dataset Operativo (`reporte_operaciones.csv`):** Se consolidó un archivo exclusivo para el Área de Operaciones que correlaciona el caudal de entrada, la energía de aireación, los lodos generados y el DBO. Esto permite detectar alertas tempranas de ineficiencia de manera focalizada.
* **Dataset Ambiental (`reporte_ambiental.csv`):** Se estructuró un reporte ciego de variables operativas, enfocado 100% en el DBO del efluente tratado y el estado normativo, listo para ser adjuntado como evidencia reproducible ante fiscalizaciones.
* **Hallazgos Visuales:** El dashboard exploratorio permitió aislar las plantas con mayor varianza en sus descargas, facilitando a la gerencia la priorización de inversiones en infraestructura o ajustes en las cargas contaminantes de entrada.