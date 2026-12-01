# Perfume Intelligence Analytics

![Status](https://img.shields.io/badge/status-active-success)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Dataset](https://img.shields.io/badge/dataset-42k%20perfumes-purple)
![License](https://img.shields.io/badge/license-MIT-green)

## Estado del Proyecto

✅ Fase 0 - Data Acquisition & Profiling

✅ Fase 1 - Market & Brand Intelligence

🚧 Fase 2 - Perfumer & Consumer Intelligence

⏳ Fase 3 - Olfactory Intelligence

Dataset: 42.095 perfumes

Insights generados: 8

Visualizaciones generadas: 9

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

---

# Hallazgos Destacados

### Mercado

- Zara lidera el dataset con 772 perfumes registrados.

### Evolución Histórica

- La década de 2010 registra el mayor volumen de lanzamientos (13.909 perfumes).

### Expansión del Mercado

- La década de 2000 presenta la mayor aceleración histórica (+214.62%).

### Consumidores

- La correlación entre popularidad y valoración es de solo 0.0897.

### Perfumistas

- Alberto Morillas lidera por volumen creativo.
- Jacques Guerlain lidera por valoración promedio.

---

# Dataset

## Fuente

https://huggingface.co/datasets/junyeong-nero/perfume-dataset

## Estadísticas Generales

| Métrica | Valor |
|----------|----------|
| Registros | 42.095 |
| Columnas | 18 |
| Marcas Únicas | 1.408 |
| Perfumes Únicos | 39.783 |
| Cobertura Ratings | 69.65% |
| Año Inicial | 1709 |
| Año Final | 2024 |

## Variables Principales

```text
brand_name
perfume_name
release_year
concentration
perfumer
top_notes
middle_notes
base_notes
main_accords
rating
review_count
```

---

# Arquitectura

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

# Estructura del Proyecto

```text
perfume-intelligence-analytics/
│
├── data/
├── outputs/
│   ├── charts/
│   ├── tables/
│   ├── reports/
│   └── insights/
│
├── src/
│   ├── phase_0/
│   ├── phase_1/
│   ├── phase_2/
│   ├── phase_3/
│   └── utils/
│
├── initialize_project.bat
├── requirements.txt
├── README.md
└── LICENSE
```

---

# Fase 0 — Data Acquisition & Profiling ✅

## Objetivos Completados

- Descarga automática del dataset
- Validación e integridad de datos
- Data profiling
- Data quality assessment
- Reportes automatizados

## Resultados

### Calidad Temporal

```text
1709 - 2024
```

### Cobertura de Ratings

```text
29.321 perfumes valorados
69.65% de cobertura
```

### Calidad de Datos

| Campo | Valores Nulos |
|----------|----------|
| release_year | 11.551 |
| rating | 12.774 |
| concentration | 32.300 |

---

# Fase 1 — Market & Brand Intelligence ✅

Estado: ✅ Completada

## Objetivo

Comprender la estructura histórica y competitiva del mercado de perfumes.

---

## Análisis Realizados

### Brand Analysis

Entregables:

```text
top_brands.csv
top_brands.png
phase_1_insights.md
```

Hallazgos:

- Zara lidera el dataset con 772 perfumes.
- Avon ocupa la segunda posición.
- Bath & Body Works ocupa la tercera posición.
- Las 10 marcas principales acumulan 6.773 perfumes.

---

### Historical Analysis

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

### Hallazgos Históricos

#### Década dominante

```text
2010s → 13.909 perfumes
```

#### Mayor crecimiento histórico

```text
2000s → +214.62%
```

#### Dominancia moderna

```text
26.225 perfumes
```

representan:

```text
85.86%
```

de todos los registros con año conocido.

---

## Estado

```text
✅ Fase 1 completada
```

---

# Fase 2 — Perfumer & Consumer Intelligence 🚧

Estado: 🚧 En progreso

## Objetivo

Comprender cómo perciben los consumidores las fragancias, identificar las marcas y perfumistas mejor valorados y estudiar la relación entre popularidad y calidad percibida.

---

## Top Rated Perfumes

Entregables:

```text
top_rated_perfumes.csv
top_rated_perfumes.png
```

Hallazgos:

- Guerlain aparece repetidamente entre los perfumes mejor valorados.
- Las fragancias históricas mantienen una fuerte apreciación.
- Los perfumes de nicho dominan buena parte del ranking.

---

## Brand Ratings

Entregables:

```text
brand_ratings.csv
brand_ratings.png
brand_ratings_insights.md
```

Hallazgos:

- Henry Jacques obtuvo la valoración promedio más alta.
- Ensar Oud, Roja Parfums y Amouage destacan por su consistencia.
- Cuota de mercado y valoración siguen patrones diferentes.

---

## Top Perfumers

Entregables:

```text
top_perfumers.csv
top_perfumers.png
top_perfumers_insights.md
```

Hallazgos:

- Alberto Morillas lidera con 461 perfumes.
- Dominique Ropion, Olivier Cresp y Thierry Wasser aparecen entre los más prolíficos.
- El dataset incluye tanto individuos como casas de composición.

---

## Top Rated Perfumers

Entregables:

```text
top_rated_perfumers.csv
top_rated_perfumers.png
top_rated_perfumers_insights.md
```

Hallazgos:

- Jacques Guerlain lidera por valoración promedio.
- Germaine Cellier, Edmond Roudnitska y François Coty aparecen entre los más apreciados.
- La productividad y la valoración representan dimensiones distintas.

---

## Rating vs Popularity

Entregables:

```text
rating_vs_review_count.csv
rating_vs_review_count.png
rating_vs_review_count_insights.md
```

Resultado principal:

```text
Correlation = 0.0897
```

Interpretación:

- La popularidad y la valoración presentan una relación extremadamente débil.
- Los perfumes más populares no son necesariamente los mejor valorados.
- La satisfacción del consumidor depende de factores diferentes al volumen de reseñas.

---

## Estado

```text
🚧 Fase 2 en progreso
```

Pendientes:

- Weighted Rating Models
- Consumer Segmentation
- Perfumer-Brand Relationships
- Consumer Preference Patterns

---

# Fase 3 — Olfactory Intelligence ⏳

## Objetivos

- Notas más utilizadas
- Notas mejor valoradas
- Acordes dominantes
- Tendencias históricas
- Combinaciones frecuentes
- Redes olfativas

Entregables previstos:

```text
top_notes.csv
top_accords.csv
best_note_combinations.csv
olfactory_trends.csv
```

---

# Roadmap

## ✅ Fase 0

- Data Acquisition
- Profiling
- Data Quality Assessment

## ✅ Fase 1

- Top Brands Analysis
- Historical Analysis
- Release Growth Analysis
- Market Intelligence

## 🚧 Fase 2

- Top Rated Perfumes
- Brand Ratings
- Top Perfumers
- Top Rated Perfumers
- Popularity vs Rating
- Consumer Intelligence

## ⏳ Fase 3

- Olfactory Intelligence

## ⏳ Fase 4

- Interactive Dashboard
- Data Storytelling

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
Matplotlib
Seaborn
HuggingFace Hub
Git
GitHub
```

---

# Instalación

```bash
pip install -r requirements.txt
```

---

# Ejecución Principal

```bash
python -m src.utils.download_dataset

python -m src.phase_0.data_profiling

python -m src.phase_0.generate_profile_report
```

---

# Licencia

MIT License

---

# Autor

Ingdevalex

Proyecto de análisis de datos orientado a inteligencia de mercado, comportamiento del consumidor e investigación aplicada a la industria global de la perfumería.