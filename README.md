✈️# competitividad-vuelos


Pipeline ETL y tablero de análisis para monitorear la competitividad de precios de vuelos: extrae datos, los limpia y valida, los carga en una base consultable con SQL y los visualiza en Power BI.

🚧 Estado del proyecto: en desarrollo. El pipeline ETL está en construcción y el tablero de Power BI está en proceso de finalización. Ver Roadmap.

🎯 Objetivo

Responder preguntas como:

¿Qué tan competitivo es nuestro precio frente a otras fuentes/aerolíneas para una misma ruta y fecha?
¿Cómo varía la competitividad según ruta, anticipación de compra o temporada?
¿Cuán sensible es la métrica de competitividad ante cambios externos (por ejemplo, variaciones de precio o de cobertura de datos)?
¿El pipeline está funcionando bien? (métricas de control para detectar incidencias a tiempo)



🧱 Arquitectura
Fuentes de datos  →  Extracción  →  Transformación  →  Carga  →  Power BI
 [COMPLETAR]         (Python)       (Pandas)          (SQL)      (Tablero)
                                         │
                                         └──► Métricas de control (calidad / monitoreo)
Extract: obtención de los datos de vuelos desde [COMPLETAR: archivos CSV / API / scraping / base].
Transform: limpieza, estandarización y validación (duplicados, nulos, formatos de fecha, moneda, rutas).
Load: almacenamiento en [COMPLETAR: SQLite / PostgreSQL / BigQuery / CSV procesados].
Monitoreo: métricas de control del ETL (cantidad de registros, % de nulos, duplicados, rangos válidos).



Visualización: tablero en Power BI conectado a los datos procesados.




🛠️ Stack tecnológico
Área	Herramientas
Lenguaje	Python
Procesamiento	Pandas
Consultas	SQL
Visualización	Power BI
Entorno	GitHub Codespaces, Git y GitHub
