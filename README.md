# Perfume Intelligence Analytics

![Status](https://img.shields.io/badge/status-completed-success)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Dataset](https://img.shields.io/badge/dataset-42k%20perfumes-purple)
![Version](https://img.shields.io/badge/version-v5.0-success)
![License](https://img.shields.io/badge/license-MIT-green)

## Estado del Proyecto

✅ Fase 0 - Data Acquisition & Profiling

✅ Fase 1 - Market & Brand Intelligence

✅ Fase 2 - Perfumer & Consumer Intelligence

✅ Fase 3 - Olfactory Intelligence

✅ Fase 4 - Executive Reporting & Visualization

Proyecto finalizado

Versión: v5.0

Dataset: 42.095 perfumes

Fuente: Parfumo TidyTuesday Dataset

---

# Descripción General

Perfume Intelligence Analytics es un proyecto de análisis de datos aplicado a la industria de la perfumería.

A partir de más de 42.000 registros de perfumes se construyó un flujo analítico completo para estudiar:

- Mercado de fragancias
- Evolución histórica
- Marcas
- Perfumistas
- Comportamiento del consumidor
- Inteligencia olfativa

El proyecto integra análisis exploratorio, inteligencia de mercado, comportamiento del consumidor, patrones olfativos y visualización de resultados.

---

# Hallazgos Principales

### Mercado

- Zara lidera por volumen de perfumes.
- La década de 2010 registra el mayor número de lanzamientos.
- La década de 2000 presenta la mayor aceleración de crecimiento.
- El 85.86% de los perfumes pertenecen al siglo XXI.

### Consumidor

- La correlación entre popularidad y valoración es de 0.0897.
- Los perfumes más populares no son necesariamente los mejor valorados.
- Las marcas mejor valoradas son distintas de las líderes por volumen.

### Perfumistas

- Alberto Morillas lidera por producción.
- Jacques Guerlain lidera por valoración promedio.

### Inteligencia Olfativa

- Musk, Bergamot y Sandalwood dominan el mercado.
- Floral, Spicy y Sweet son los acordes más frecuentes.
- White Ambergris, Oud y Grasse Jasmine aparecen repetidamente en perfumes altamente valorados.
- Los perfumes mejor valorados favorecen perfiles orientales, resinosos, animales y de cuero.

---

# Dataset

Fuente:

https://huggingface.co/datasets/junyeong-nero/perfume-dataset

## Estadísticas

| Métrica | Valor |
|----------|----------|
| Registros | 42.095 |
| Perfumes Únicos | 39.783 |
| Marcas Únicas | 1.408 |
| Columnas | 18 |
| Cobertura Ratings | 69.65% |
| Años Cubiertos | 1709-2024 |

---

# Arquitectura

```text
RAW DATA
    ↓
DOWNLOAD
    ↓
LOAD
    ↓
PROFILING
    ↓
DATA QUALITY
    ↓
ANALYSIS
    ↓
INSIGHTS
    ↓
REPORTS
```

---

# Estructura del Proyecto

```text
perfume-intelligence-analytics/
│
├── data/
├── outputs/
│   ├── tables/
│   ├── charts/
│   ├── insights/
│   ├── reports/
│   └── final_report/
│
├── src/
│   ├── phase_0/
│   ├── phase_1/
│   ├── phase_2/
│   ├── phase_3/
│   ├── phase_4/
│   └── utils/
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# Resumen de Fases

## ✅ Fase 0 — Data Acquisition & Profiling

- Descarga automática
- Validación
- Data profiling
- Evaluación de calidad

## ✅ Fase 1 — Market & Brand Intelligence

- Ranking de marcas
- Evolución histórica
- Crecimiento del mercado
- Análisis temporal

## ✅ Fase 2 — Perfumer & Consumer Intelligence

- Top Rated Perfumes
- Brand Ratings
- Top Perfumers
- Top Rated Perfumers
- Rating vs Popularity
- Weighted Ratings

## ✅ Fase 3 — Olfactory Intelligence

- Top Notes
- Top Accords
- Best Rated Notes
- Best Rated Accords
- Note Cooccurrence
- Best Rated Note Combinations
- Successful Olfactory Signature

## ✅ Fase 4 — Executive Reporting & Visualization

- Executive Report
- Streamlit Dashboard
- Consolidación de hallazgos

---

# Stack Tecnológico

## Lenguaje

```text
Python
```

## Procesamiento de Datos

```text
Pandas
NumPy
PyArrow
```

## Visualización

```text
Matplotlib
Seaborn
Streamlit
```

## Adquisición de Datos

```text
Hugging Face Hub
FSSpec
```

## Documentación y Reportes

```text
Markdown
Pathlib
```

## Control de Versiones

```text
Git
GitHub
```

---

# Resultados Generados

```text
outputs/tables/
outputs/charts/
outputs/insights/
outputs/reports/
outputs/final_report/
```

Informe ejecutivo:

```text
outputs/final_report/perfume_intelligence_report.md
```

Dashboard:

```text
src/phase_4/streamlit_dashboard.py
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

python -m src.phase_4.generate_executive_report

python -m streamlit run src/phase_4/streamlit_dashboard.py
```

---

# Licencia

MIT License

---

# Autor

Ingdevalex

Proyecto de análisis de datos e inteligencia olfativa aplicado a la industria global de la perfumería.
