# Perfume Intelligence Analytics

![Status](https://img.shields.io/badge/status-active-success)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Dataset](https://img.shields.io/badge/dataset-42k%20perfumes-purple)
![License](https://img.shields.io/badge/license-MIT-green)

## Estado del Proyecto

🟢 Fase 0 Completada

🟢 Fase 1 Completada

⏳ Fase 2 - Perfumer & Consumer Intelligence

⏳ Fase 3 - Olfactory Intelligence

Dataset: 42.095 perfumes

Fuente: Parfumo TidyTuesday Dataset

---

# Descripción General

Perfume Intelligence Analytics es un proyecto de análisis de datos orientado a la industria de la perfumería.

El objetivo consiste en transformar más de 42.000 registros de perfumes en conocimiento accionable sobre:

- Mercado de fragancias
- Marcas
- Perfumistas
- Comportamiento del consumidor
- Tendencias olfativas
- Evolución histórica de la industria

El proyecto está construido utilizando exclusivamente Python y una arquitectura modular para facilitar la reproducibilidad, escalabilidad y mantenimiento.

---

# Objetivos

El proyecto busca responder preguntas como:

## Mercado

- ¿Qué marcas dominan el mercado?
- ¿Cómo evoluciona el número de lanzamientos?
- ¿Qué concentraciones son las más utilizadas?

## Perfumistas

- ¿Qué perfumistas son los más prolíficos?
- ¿Qué perfumistas consiguen mejores valoraciones?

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
42.095 registros
```

## Estructura Principal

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

## Hallazgos Iniciales

| Métrica | Valor |
|----------|----------|
| Registros | 42.095 |
| Columnas | 18 |
| Marcas Únicas | 1.408 |
| Perfumes Únicos | 39.783 |
| Cobertura Ratings | 69.65% |
| Año Inicial | 1709 |
| Año Final | 2024 |

---

# Arquitectura del Proyecto

```text
RAW DATA
    │
    ▼
DOWNLOAD
    │
    ▼
LOAD
    │
    ▼
PROFILING
    │
    ▼
DATA QUALITY
    │
    ▼
ANALYSIS
    │
    ▼
INSIGHTS
    │
    ▼
REPORTS & VISUALIZATIONS
```

---

# Estructura del Repositorio

```text
perfume-intelligence-analytics/
│
├── data/
│   ├── raw/
│   │   └── perfume_dataset.parquet
│   │
│   └── processed/
│
├── outputs/
│   ├── charts/
│   ├── reports/
│   │   └── data_profile_report.md
│   ├── tables/
│   └── insights/
│
├── src/
│   ├── __init__.py
│   │
│   ├── phase_0/
│   │   ├── __init__.py
│   │   ├── verify_dataset.py
│   │   ├── data_profiling.py
│   │   ├── data_quality.py
│   │   └── generate_profile_report.py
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
│       ├── __init__.py
│       ├── loader.py
│       └── download_dataset.py
│
├── initialize_project.bat
├── main.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

# Automatización del Proyecto

El proyecto incluye un script que genera automáticamente toda la estructura base.

Archivo:

```text
initialize_project.bat
```

Características:

✅ Idempotente

✅ No sobrescribe archivos existentes

✅ Compatible con Windows

✅ Prepara la estructura completa para nuevos proyectos

---

# Fase 0 — Data Acquisition & Profiling ✅

## Objetivos Completados

- Descarga automática del dataset
- Implementación del loader reutilizable
- Verificación de integridad
- Data profiling
- Data quality assessment
- Generación automática de reportes

## Resultados

### Calidad de Datos

| Campo | Valores Nulos |
|----------|----------|
| release_year | 11.551 |
| rating | 12.774 |
| concentration | 32.300 |

### Calidad Temporal

```text
1709 - 2024
```

### Ratings

```text
29.321 perfumes valorados
69.65% de cobertura
```

### Información Olfativa

```text
top_notes       -> numpy.ndarray
middle_notes    -> numpy.ndarray
base_notes      -> numpy.ndarray
main_accords    -> numpy.ndarray
```

Lo anterior permite realizar análisis de frecuencia, clustering y redes de notas sin procesos adicionales de limpieza.

---

# Fase 1 — Market & Brand Intelligence

Estado: ⏳ Pendiente

## Objetivos

- Ranking de marcas
- Evolución histórica de lanzamientos
- Distribución por concentración
- Participación relativa de mercado

## Entregables

```text
top_brands.csv
perfumes_by_year.csv
concentration_distribution.csv
```

---

# Fase 2 — Perfumer & Consumer Intelligence

Estado: ⏳ Pendiente

## Objetivos

- Perfumistas más prolíficos
- Marcas mejor valoradas
- Perfumes mejor valorados
- Relación rating/popularidad

## Entregables

```text
top_perfumers.csv
top_rated_perfumes.csv
brand_ratings.csv
```

---

# Fase 3 — Olfactory Intelligence

Estado: ⏳ Pendiente

## Objetivos

- Notas más utilizadas
- Notas mejor valoradas
- Acordes dominantes
- Tendencias históricas
- Combinaciones frecuentes

## Entregables

```text
top_notes.csv
top_accords.csv
best_note_combinations.csv
olfactory_trends.csv
```

---

# Roadmap

## ✅ Fase 0

- Arquitectura inicial
- Descarga de datos
- Data profiling
- Data quality assessment
- Reporte automatizado

## ⏳ Fase 1
# Fase 1 — Market & Brand Intelligence ✅

Estado: ✅ Completada

## Objetivo

Comprender la estructura histórica y competitiva del mercado de perfumes.

---

## Análisis Realizados

### Brand Analysis

Se analizaron las marcas con mayor representación dentro del dataset.

Entregables:

```text
top_brands.csv
top_brands.png
phase_1_insights.md
```

Principales hallazgos:

- Zara lidera el dataset con 772 perfumes.
- Avon ocupa la segunda posición con 574 perfumes.
- Bath & Body Works ocupa la tercera posición con 536 perfumes.
- Las 10 marcas más representadas acumulan 6.773 perfumes.

---

### Historical Release Analysis

Se analizó la evolución temporal de la industria mediante:

- Lanzamientos por año
- Lanzamientos por década
- Crecimiento histórico

Entregables:

```text
perfumes_by_year.csv
perfumes_by_year.png

perfumes_by_decade.csv
perfumes_by_decade.png

release_growth.csv
release_growth.png
```

---

### Historical Insights

Insight destacado:

```text
La década de 2010 representa el mayor volumen
de lanzamientos registrado en el dataset.

13.909 perfumes fueron lanzados
durante dicho periodo.
```

---

### Market Expansion

Se identificó el periodo de mayor aceleración histórica del mercado.

Resultado:

```text
Década de 2000
```

Crecimiento:

```text
214.62%
```

respecto a la década anterior.

---

### Dominancia Moderna

Perfumes lanzados desde el año 2000:

```text
26.225 perfumes
```

Representan:

```text
85.86%
```

de todos los registros con año de lanzamiento conocido.

---

## Archivos Generados

### Tablas

```text
top_brands.csv

perfumes_by_year.csv

perfumes_by_decade.csv

release_growth.csv
```

### Visualizaciones

```text
top_brands.png

perfumes_by_year.png

perfumes_by_decade.png

release_growth.png
```

### Insights

```text
phase_1_insights.md

perfumes_by_decade_insights.md

release_growth_insights.md
```

---

## Conclusiones de la Fase

### Hallazgo 1

El ecosistema representado por el dataset está compuesto por más de:

```text
1.408 marcas
```

---

### Hallazgo 2

La década de:

```text
2010s
```

presenta la mayor actividad observada en el dataset.

---

### Hallazgo 3

La mayor aceleración histórica ocurrió durante:

```text
2000s
```

con un crecimiento de:

```text
214.62%
```

---

### Hallazgo 4

La perfumería moderna domina claramente el dataset.

Más del:

```text
85%
```

de los perfumes registrados pertenecen al siglo XXI.

---

## Estado

```text
✅ Fase 1 completada
```
## ⏳ Fase 2

- Consumer Intelligence
- Perfumer Intelligence

## ⏳ Fase 3

- Olfactory Intelligence

## ⏳ Fase 4

- Dashboard interactivo
- Storytelling de datos

## ⏳ Fase 5

- NLP sobre reseñas
- Sistemas de recomendación
- Modelos predictivos

---

# Tecnologías

```text
Python
Pandas
NumPy
PyArrow
FSSpec
HuggingFace Hub
Matplotlib
Seaborn
Git
GitHub
```

---

# Instalación

```bash
pip install -r requirements.txt
```

---

# Ejecutar Descarga

```bash
python -m src.utils.download_dataset
```

---

# Generar Data Profiling

```bash
python -m src.phase_0.data_profiling
```

---

# Generar Reporte

```bash
python -m src.phase_0.generate_profile_report
```

---

# Licencia

Este proyecto está distribuido bajo licencia MIT.

---

# Autor

Ingdevalex

Proyecto enfocado en análisis de datos, inteligencia de mercado e investigación aplicada a la industria de la perfumería.
