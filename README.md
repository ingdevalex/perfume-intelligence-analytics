# Perfume Intelligence Analytics

**Estado:** 🟢 En Desarrollo  
**Versión:** 1.0  
**Dataset:** 42.095 perfumes  
**Fuente:** Parfumo TidyTuesday Dataset

---

# Descripción General

Perfume Intelligence Analytics es un proyecto de análisis de datos orientado a la industria de la perfumería.

El objetivo es transformar más de 42.000 registros de perfumes en conocimiento accionable sobre:

- Mercado de fragancias
- Marcas
- Perfumistas
- Comportamiento de consumidores
- Tendencias olfativas
- Evolución histórica de la perfumería

El proyecto está diseñado para desarrollarse completamente mediante scripts Python (`.py`) siguiendo buenas prácticas de ingeniería de datos y análisis reproducible.

---

# Objetivos del Proyecto

El proyecto busca responder preguntas como:

## Mercado

- ¿Qué marcas dominan el mercado?
- ¿Cómo ha evolucionado la cantidad de perfumes a lo largo del tiempo?
- ¿Qué concentraciones son las más utilizadas?

## Perfumistas

- ¿Quiénes son los perfumistas más prolíficos?
- ¿Qué perfumistas obtienen mejores valoraciones?

## Consumidores

- ¿Qué perfumes reciben mejores ratings?
- ¿Existe relación entre popularidad y valoración?

## Inteligencia Olfativa

- ¿Qué notas aparecen con mayor frecuencia?
- ¿Qué acordes dominan la perfumería moderna?
- ¿Cómo han evolucionado las tendencias olfativas?
- ¿Existen patrones asociados a perfumes altamente valorados?

---

# Dataset

## Nombre

Perfume Dataset

## Repositorio

https://huggingface.co/datasets/junyeong-nero/perfume-dataset

## Fuente Original

```text
parfumo_tidytuesday
```

## Tamaño

```text
42.095 perfumes
```

## Esquema Principal

```text
source
source_record_id
source_url
brand_name
perfume_name
release_year
concentration
perfumer
top_notes
middle_notes
base_notes
main_accords
description
rating
review_count
reviews
crawled_at
raw_file_name
```

## Citación

```text
junyeong-nero
Perfume Dataset
https://huggingface.co/datasets/junyeong-nero/perfume-dataset
```

---

# Arquitectura del Proyecto

El proyecto sigue un flujo de análisis reproducible.

```text
RAW DATA
    │
    ▼
INGESTA
    │
    ▼
LIMPIEZA
    │
    ▼
TRANSFORMACIÓN
    │
    ▼
ANÁLISIS
    │
    ▼
INSIGHTS
    │
    ▼
REPORTES Y VISUALIZACIONES
```

---

# Estructura del Repositorio

```text
perfume-intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── outputs/
│   ├── charts/
│   ├── reports/
│   ├── tables/
│   └── insights/
│
├── src/
│   ├── __init__.py
│   │
│   ├── phase_1/
│   │   └── __init__.py
│   │
│   ├── phase_2/
│   │   └── __init__.py
│   │
│   ├── phase_3/
│   │   └── __init__.py
│   │
│   └── utils/
│       └── __init__.py
│
├── creacion-carpetas.bat
├── main.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

# Automatización de la Estructura

El proyecto incluye el archivo:

```text
creacion-carpetas.bat
```

Su objetivo es permitir que cualquier usuario pueda recrear la estructura base del repositorio de forma automática.

## Características

✅ Idempotente

✅ Seguro

✅ No sobrescribe archivos existentes

✅ Reutilizable

✅ Compatible con Windows

✅ Genera paquetes Python preparados para crecimiento futuro

---

## Contenido Actual

```bat
@echo off

echo ==========================================
echo PERFUME INTELLIGENCE PROJECT SETUP
echo ==========================================
echo.

mkdir data 2>nul
mkdir data\raw 2>nul
mkdir data\processed 2>nul

mkdir outputs 2>nul
mkdir outputs\charts 2>nul
mkdir outputs\reports 2>nul
mkdir outputs\tables 2>nul
mkdir outputs\insights 2>nul

mkdir src 2>nul
mkdir src\phase_1 2>nul
mkdir src\phase_2 2>nul
mkdir src\phase_3 2>nul
mkdir src\utils 2>nul

if not exist README.md (
    type nul > README.md
)

if not exist requirements.txt (
    type nul > requirements.txt
)

if not exist main.py (
    type nul > main.py
)

if not exist .gitignore (
    type nul > .gitignore
)

if not exist LICENSE (
    type nul > LICENSE
)

if not exist src\__init__.py (
    type nul > src\__init__.py
)

if not exist src\phase_1\__init__.py (
    type nul > src\phase_1\__init__.py
)

if not exist src\phase_2\__init__.py (
    type nul > src\phase_2\__init__.py
)

if not exist src\phase_3\__init__.py (
    type nul > src\phase_3\__init__.py
)

if not exist src\utils\__init__.py (
    type nul > src\utils\__init__.py
)

echo.
echo ==========================================
echo Estructura validada correctamente
echo No se sobrescribieron archivos existentes
echo ==========================================
echo.

pause
```

---

# Descripción de Directorios

## data/

Contiene los datos utilizados en el análisis.

### raw/

Datos originales descargados.

Ejemplo:

```text
perfume_dataset.parquet
```

### processed/

Datos transformados y listos para análisis.

Ejemplos:

```text
perfumes_clean.parquet
notes_exploded.parquet
accords_clean.parquet
```

---

## src/

Contiene todo el código fuente.

### phase_1/

Análisis de mercado y marcas.

### phase_2/

Análisis de consumidores y perfumistas.

### phase_3/

Inteligencia olfativa y tendencias.

### utils/

Funciones reutilizables para todo el proyecto.

Ejemplos:

```text
loader.py
charts.py
exports.py
```

---

## outputs/

Contiene todos los resultados producidos por los análisis.

### charts/

Visualizaciones exportadas.

### reports/

Reportes de resultados.

### tables/

Tablas derivadas.

### insights/

Conclusiones y hallazgos de negocio.

---

# KPIs del Proyecto

## KPIs de Mercado

- Número de perfumes por año
- Número de marcas activas
- Concentraciones dominantes
- Evolución histórica

## KPIs de Consumidor

- Rating promedio
- Perfumes mejor valorados
- Popularidad por número de reseñas
- Marcas mejor valoradas

## KPIs Olfativos

- Notas más utilizadas
- Notas mejor valoradas
- Acordes dominantes
- Combinaciones frecuentes
- Evolución histórica de notas

---

# Fase 1 — Market & Brand Intelligence

## Objetivo

Comprender la estructura general del mercado de perfumes.

---

## Entregables

### Tablas

```text
brand_ranking.csv
perfumes_by_year.csv
concentration_distribution.csv
```

### Visualizaciones

```text
top_brands.png
perfumes_per_year.png
concentration_distribution.png
```

---

## Insights Esperados

### Insight 1

¿Cuántas marcas existen en el dataset?

### Insight 2

¿Cuáles son las marcas con más perfumes?

### Insight 3

¿Cómo evoluciona el mercado a través de los años?

### Insight 4

¿Qué concentraciones dominan la industria?

---

## Resumen de Hallazgos

```text
[PENDIENTE]
```

---

# Fase 2 — Perfumer & Consumer Intelligence

## Objetivo

Analizar el impacto de los perfumistas y las preferencias de los consumidores.

---

## Entregables

### Tablas

```text
top_perfumers.csv
top_rated_perfumes.csv
brand_ratings.csv
```

### Visualizaciones

```text
top_perfumers.png
rating_distribution.png
rating_vs_reviews.png
```

---

## Insights Esperados

### Insight 5

Perfumistas más prolíficos.

### Insight 6

Perfumes mejor valorados.

### Insight 7

Marcas mejor valoradas.

### Insight 8

Relación entre popularidad y rating.

### Insight 9

Perfumistas con mejor consistencia.

---

## Resumen de Hallazgos

```text
[PENDIENTE]
```

---

# Fase 3 — Olfactory Intelligence

## Objetivo

Descubrir patrones, tendencias y relaciones entre notas y acordes.

---

## Entregables

### Tablas

```text
top_notes.csv
top_accords.csv
best_note_combinations.csv
olfactory_trends.csv
```

### Visualizaciones

```text
top_notes.png
top_accords.png
note_network.png
annual_note_trends.png
```

---

## Insights Esperados

### Insight 10

Notas más utilizadas.

### Insight 11

Notas mejor valoradas.

### Insight 12

Acordes dominantes.

### Insight 13

Combinaciones de notas más frecuentes.

### Insight 14

Tendencias olfativas históricas.

### Insight 15

Patrones asociados a perfumes altamente valorados.

---

## Resumen de Hallazgos

```text
[PENDIENTE]
```

---

# Roadmap

## Etapa 1 ✅

- Diseño de arquitectura
- Automatización de estructura
- Definición de objetivos
- Selección del dataset

## Etapa 2 ⏳

- Data Profiling
- Limpieza de datos
- Validación de calidad

## Etapa 3 ⏳

- Market Intelligence

## Etapa 4 ⏳

- Perfumer Intelligence
- Consumer Intelligence

## Etapa 5 ⏳

- Olfactory Intelligence

## Etapa 6 ⏳

- Dashboard
- Storytelling
- Publicación de resultados

---

# Futuras Líneas de Investigación

- Predicción de ratings
- NLP sobre reseñas
- Sistemas de recomendación
- Clustering olfativo
- Comparación Niche vs Designer
- Redes de colaboración entre perfumistas
- Dashboard Power BI
- API de consulta de perfumes

---

# Aprendizajes Esperados

Durante este proyecto se practicarán habilidades relacionadas con:

- Python
- SQL
- Pandas
- DuckDB
- Ingeniería de Datos
- Limpieza de Datos
- ETL
- Visualización
- Storytelling con Datos
- Business Intelligence

---

# Stack Tecnológico

```text
Python
Pandas
NumPy
DuckDB
Matplotlib
Seaborn
Scikit-Learn
Git
GitHub
```

---

# Licencia

Este proyecto utilizará una licencia MIT para facilitar la reutilización del código y la colaboración futura.